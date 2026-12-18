import responses

from musicai_sdk.client import MusicAiClient

FILE_URL = "https://example.com/file.wav"


@responses.activate
def test_download_file_to_bare_filename_writes_in_cwd(tmp_path, monkeypatch):
    responses.add(responses.GET, FILE_URL, body=b"audio")
    monkeypatch.chdir(tmp_path)

    MusicAiClient("key").download_file(FILE_URL, "file.wav")

    assert (tmp_path / "file.wav").read_bytes() == b"audio"


@responses.activate
def test_download_file_creates_missing_directories(tmp_path):
    responses.add(responses.GET, FILE_URL, body=b"audio")

    MusicAiClient("key").download_file(FILE_URL, str(tmp_path / "nested" / "file.wav"))

    assert (tmp_path / "nested" / "file.wav").read_bytes() == b"audio"
