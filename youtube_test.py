from youtube_transcript_api import YouTubeTranscriptApi

video_id = "d4yCWBGFCEs"   # sample video id

transcript = YouTubeTranscriptApi.get_transcript(video_id)

for line in transcript[:5]:
    print(line["text"])