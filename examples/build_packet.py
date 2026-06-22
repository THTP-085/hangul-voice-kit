from hangul_voice_kit import FrameEvidence, TranscriptSegment, build_packet

packet = build_packet(
    "demo",
    [TranscriptSegment(0, 1.8, "화면을 보세요")],
    [FrameEvidence(1.2, "frames/0001.jpg")],
)
print(packet.to_json())
