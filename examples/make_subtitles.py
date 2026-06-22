from hangul_voice_kit import TranscriptDocument, TranscriptSegment, make_subtitles

doc = TranscriptDocument(segments=(TranscriptSegment(0, 2, "안녕하세요. 반갑습니다"),))
print(make_subtitles(doc))
