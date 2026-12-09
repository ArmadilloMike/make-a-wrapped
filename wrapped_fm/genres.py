"""Genre lookup helpers."""

from __future__ import annotations

from collections import Counter
from concurrent.futures import ThreadPoolExecutor

from .listenbrainz import get_top_artists_payload
from .musicbrainz import extract_artist_mbid, lookup_artist_tag, search_artist_mbid

TAG_LOOKUP_CONCURRENCY = 4
# MusicBrainz throttles per IP, so every extra lookup adds real latency
GENRE_ARTIST_SAMPLE = 10


def _safe_lookup_tag(artist_mbid: str):
    try:
        return lookup_artist_tag(artist_mbid)
    except Exception:
        return None


def _normalise_genre(name: str) -> str:
    return " ".join(str(name or "").strip().split()).casefold()


def _dedupe_genres(tags) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for tag in tags:
        if not tag:
            continue
        label = " ".join(str(tag).strip().split())
        key = _normalise_genre(label)
        if not key or key in seen or key == "no genre":
            continue
        seen.add(key)
        result.append(label.title() if label.islower() else label)
    return result


def get_top_genres(username: str, *, range_obj=None, service: str = "listenbrainz", limit: int = 5) -> list[str]:
    artists = get_top_artists_payload(username, GENRE_ARTIST_SAMPLE, range_obj=range_obj, service=service)
    mbids = [mbid for mbid in (extract_artist_mbid(artist) for artist in artists) if mbid]
    if not mbids:
        return []

    with ThreadPoolExecutor(max_workers=min(TAG_LOOKUP_CONCURRENCY, len(mbids))) as pool:
        tags = list(pool.map(_safe_lookup_tag, mbids))

    tag_counter: Counter[str] = Counter()
    display: dict[str, str] = {}
    for tag in tags:
        if not tag:
            continue
        label = " ".join(str(tag).strip().split())
        key = _normalise_genre(label)
        if not key or key == "no genre":
            continue
        tag_counter[key] += 1
        display.setdefault(key, label.title() if label.islower() else label)

    ranked = sorted(tag_counter.items(), key=lambda item: (-item[1], item[0]))
    return [display[key] for key, _ in ranked[: max(1, limit)]]


def get_top_genre(username: str, *, range_obj=None, service: str = "listenbrainz") -> str:
    genres = get_top_genres(username, range_obj=range_obj, service=service, limit=1)
    return genres[0] if genres else "no genre"


def get_genre_for_artist(artist_name: str) -> str:
    artist_mbid = search_artist_mbid(artist_name)
    if not artist_mbid:
        return "no genre"
    tag = lookup_artist_tag(artist_mbid)
    return tag.title() if tag else "no genre"
