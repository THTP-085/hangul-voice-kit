import json

import pytest

from hangul_voice_kit.evidence_packet import FrameEvidence, build_packet
from hangul_voice_kit.models import TranscriptSegment


def test_build_packet_json():
    packet = build_packet("vid", [TranscriptSegment(0, 1, "안녕")], [FrameEvidence(0.5, "f.jpg")])
    data = json.loads(packet.to_json())
    assert data["media_id"] == "vid"
    assert data["frames"][0]["path"] == "f.jpg"


def test_frame_timestamp_validation():
    with pytest.raises(ValueError):
        FrameEvidence(-1, "bad.jpg")


def test_packet_metadata_defaults():
    assert build_packet("m", []).metadata == {}
