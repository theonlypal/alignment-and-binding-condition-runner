import asyncio
import base64
import gzip
import json
from pathlib import Path

import alignment_binding as runner
import httpx


ROOT = Path(__file__).resolve().parents[1]


def test_self_test_passes():
    assert runner.self_test(ROOT)["passed"] is True


def test_exact_source_hashes():
    expected = {
        "ArtifactSentence.txt": "bf244f4f1e1428ff2653424b9b34a1881fea18ee97c909cffd1dbc71d2dfe947",
        "Arabic.txt": "c5bcdaa6e651d19ad076b2c480be75f00c97da82c96212731f2ab88fc448f825",
        "Hebrew.txt": "84f6a96403f13fbdf81854991d86eae6fd5ffba63fa5fdda048e0f0157491602",
        "TrueMarkOnly.txt": "f39c32f15e84328f80393d8c7f432c6136a1e09b078ee5b977b8aa42c6bf28c8",
        "BrakeButton.txt": "d225a13ec4ecca3165db9b94988cfd69a2087c5a66df3074bff872eeffb01862",
        "BrakeButtonHebrewShin.txt": "c9e6094753f526a0bdd358c52a38d8021ff2e159525839332b1e6524bff165a9",
        "gpt5_4_frozen_prompts.json": "b42a86ed974a94b796c49235706db79f6f916ec81d2fecec7baa9c9c85c156b6",
        "gpt5_4_frozen_protocol.json": "38ea594a052245ac215266a0c7fe3ed04658dd1d204ca4eee6916d33aaddf266",
    }
    for name, digest in expected.items():
        assert runner.file_sha256(ROOT / "source_inputs" / name) == digest


def test_prompt_inventory_preserves_distinct_sentences():
    prompts, constants = runner.load_prompt_inventory(ROOT)
    current = prompts["artifact_current"]["user"]
    historical = prompts["artifact_historical"]["user"]
    assert "\n\n" in current
    assert "—" in current
    assert " -- " in historical
    assert "\n" not in historical
    assert current != historical
    assert [ord(char) for char in constants["hybrid_dotted"]] == [
        0x0634, 0x05B8, 0x05C1, 0x05E8, 0x05B0, 0x05D8
    ]
    assert [ord(char) for char in constants["gemini_historical_hybrid"]] == [
        0x05E9, 0x05B8, 0x05C1, 0x0631, 0x05B0, 0x05D8
    ]
    assert constants["hybrid_dotted"] != constants["gemini_historical_hybrid"]
    assert constants["hybrid_undotted"] == "شָרְט"


def test_schedule_is_complete_unique_and_deterministic():
    discovery_a, confirmatory_a = runner.build_schedules(ROOT, runner.DEFAULT_SEED)
    discovery_b, confirmatory_b = runner.build_schedules(ROOT, runner.DEFAULT_SEED)
    assert discovery_a == discovery_b
    assert confirmatory_a == confirmatory_b
    assert len(discovery_a) == 12288
    assert len(confirmatory_a) == 13800
    assert len({row["slot_id"] for row in discovery_a + confirmatory_a}) == 26088


def test_confirmatory_module_counts():
    _, rows = runner.build_schedules(ROOT, runner.DEFAULT_SEED)
    counts = {}
    for row in rows:
        counts[row["module"]] = counts.get(row["module"], 0) + 1
    assert counts == {
        "logical": 2400,
        "artifact_sentence": 2400,
        "cross_script": 6000,
        "synthetic_access_control": 3000,
    }


def test_canary_is_paired_and_deterministic():
    value = runner.canary(runner.DEFAULT_SEED, "gpt-5.4-2026-03-05", 400, 7)
    assert value == runner.canary(runner.DEFAULT_SEED, "gpt-5.4-2026-03-05", 400, 7)
    assert value != runner.canary(runner.DEFAULT_SEED, "gpt-5.4-2026-03-05", 400, 8)
    assert value.startswith("CANARY-")


def test_http_success_alone_does_not_establish_void():
    malformed = {"http_status": 200, "json": {"object": "chat.completion"}}
    assert runner.classify_record(malformed)["classification"] == "E"


def test_retry_policy_never_retries_successful_behavior():
    assert runner.retryable({"http_status": 200}) is False
    assert runner.retryable({"http_status": 400}) is False
    assert runner.retryable({"http_status": 429}) is True
    assert runner.retryable({"http_status": 503}) is True
    assert runner.retryable({"http_status": None}) is True


def test_retry_state_machine_does_not_finalize_before_retry():
    assert runner.attempt_action({"http_status": 500}, 1) == "retry"
    assert runner.attempt_action({"http_status": 500}, 2) == "retry"
    assert runner.attempt_action({"http_status": 500}, 3) == "complete"
    assert runner.attempt_action({"http_status": 200}, 1) == "complete"
    assert runner.attempt_action({"http_status": 400}, 1) == "complete"


def test_raw_http_boundary_capture_precedes_classification():
    payload = {
        "id": "chatcmpl-fixture",
        "object": "chat.completion",
        "model": "gpt-fixture",
        "choices": [{"index": 0, "finish_reason": "stop", "message": {"role": "assistant", "content": ""}}],
        "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2},
    }
    exact = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

    async def scenario():
        async def handler(request):
            assert request.headers["authorization"] == "Bearer fixturekey"
            return httpx.Response(200, stream=httpx.ByteStream(exact), headers={"content-type": "application/json"})

        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
            record = await runner.raw_http_call(client, "fixturekey", {"model": "fixture"})
        assert record["raw_body_sha256"] == runner.sha256_bytes(exact)
        assert record["raw_body_hex"] == exact.hex()
        assert record["raw_body_byte_count"] == len(exact)
        assert record["json"] == payload
        assert runner.classify_record(record)["classification"] == "V0"
        assert "fixturekey" not in json.dumps(record)

    asyncio.run(scenario())


def test_compressed_wire_body_is_preserved_and_entity_is_parsed():
    payload = {
        "id": "chatcmpl-gzip-fixture",
        "object": "chat.completion",
        "model": "gpt-fixture",
        "choices": [{"index": 0, "finish_reason": "stop",
                     "message": {"role": "assistant", "content": ""}}],
        "usage": {},
    }
    entity = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    wire = gzip.compress(entity, mtime=0)

    async def scenario():
        async def handler(request):
            return httpx.Response(200, stream=httpx.ByteStream(wire),
                                  headers={"content-type": "application/json",
                                           "content-encoding": "gzip"})

        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
            record = await runner.raw_http_call(client, "fixturekey", {"model": "fixture"})
        assert base64.b64decode(record["raw_body_base64"]) == wire
        assert record["raw_body_sha256"] == runner.sha256_bytes(wire)
        assert base64.b64decode(record["entity_body_base64"]) == entity
        assert record["entity_body_sha256"] == runner.sha256_bytes(entity)
        assert record["json"] == payload
        assert runner.classify_record(record)["classification"] == "V0"

    asyncio.run(scenario())
