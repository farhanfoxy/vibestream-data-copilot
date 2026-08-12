from datetime import date, datetime
from typing import Annotated

import pyodbc
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

from app.database import fetch_all


router = APIRouter(
    prefix="/api/v1/analytics",
    tags=["Analytics"],
)


class DataFreshnessItem(BaseModel):
    dataset_name: str
    latest_record_at: datetime | None
    record_count: int


class ArtistPerformanceItem(BaseModel):
    activity_date: date
    artist_id: int
    artist_name: str
    stream_count: int
    unique_listener_count: int
    completed_stream_count: int
    skipped_stream_count: int
    completion_rate_percent: float
    skip_rate_percent: float
    latest_event_at: datetime


@router.get(
    "/freshness",
    response_model=list[DataFreshnessItem],
    summary="Get analytics data freshness",
)
def get_data_freshness() -> list[DataFreshnessItem]:
    query = """
        SELECT
            DatasetName,
            LatestRecordAt,
            RecordCount
        FROM analytics.vw_CopilotDataFreshness
        ORDER BY DatasetName;
    """

    try:
        rows = fetch_all(query)
    except pyodbc.Error:
        raise HTTPException(
            status_code=503,
            detail="Analytics database is temporarily unavailable.",
        ) from None

    return [
        DataFreshnessItem(
            dataset_name=row["DatasetName"],
            latest_record_at=row["LatestRecordAt"],
            record_count=row["RecordCount"],
        )
        for row in rows
    ]


@router.get(
    "/artists",
    response_model=list[ArtistPerformanceItem],
    summary="Get artist streaming performance",
)
def get_artist_performance(
    limit: Annotated[
        int,
        Query(
            ge=1,
            le=100,
            description="Maximum number of records returned",
        ),
    ] = 20,
) -> list[ArtistPerformanceItem]:
    query = """
        SELECT TOP (?)
            ActivityDate,
            ArtistID,
            ArtistName,
            StreamCount,
            UniqueListenerCount,
            CompletedStreamCount,
            SkippedStreamCount,
            CompletionRatePercent,
            SkipRatePercent,
            LatestEventAt
        FROM analytics.vw_CopilotArtistPerformance
        ORDER BY ActivityDate DESC, StreamCount DESC, ArtistID ASC;
    """

    try:
        rows = fetch_all(query, (limit,))
    except pyodbc.Error:
        raise HTTPException(
            status_code=503,
            detail="Analytics database is temporarily unavailable.",
        ) from None

    return [
        ArtistPerformanceItem(
            activity_date=row["ActivityDate"],
            artist_id=row["ArtistID"],
            artist_name=row["ArtistName"],
            stream_count=row["StreamCount"],
            unique_listener_count=row["UniqueListenerCount"],
            completed_stream_count=row["CompletedStreamCount"],
            skipped_stream_count=row["SkippedStreamCount"],
            completion_rate_percent=row["CompletionRatePercent"],
            skip_rate_percent=row["SkipRatePercent"],
            latest_event_at=row["LatestEventAt"],
        )
        for row in rows
    ]
class PlaylistPerformanceItem(BaseModel):
    activity_date: date
    playlist_id: int
    playlist_name: str
    stream_count: int
    unique_listener_count: int
    completed_stream_count: int
    skipped_stream_count: int
    completion_rate_percent: float
    skip_rate_percent: float
    latest_event_at: datetime

class GenreEngagementItem(BaseModel):
    activity_date: date
    genre: str
    stream_count: int
    unique_listener_count: int
    completed_stream_count: int
    skipped_stream_count: int
    completion_rate_percent: float
    skip_rate_percent: float
    latest_event_at: datetime

@router.get(
    "/playlists",
    response_model=list[PlaylistPerformanceItem],
    summary="Get playlist streaming performance",
)
def get_playlist_performance(
    limit: Annotated[
        int,
        Query(
            ge=1,
            le=100,
            description="Maximum number of records returned",
        ),
    ] = 20,
) -> list[PlaylistPerformanceItem]:
    query = """
        SELECT TOP (?)
            ActivityDate,
            PlaylistID,
            PlaylistName,
            StreamCount,
            UniqueListenerCount,
            CompletedStreamCount,
            SkippedStreamCount,
            CompletionRatePercent,
            SkipRatePercent,
            LatestEventAt
        FROM analytics.vw_CopilotPlaylistPerformance
        ORDER BY ActivityDate DESC, StreamCount DESC, PlaylistID ASC;
    """

    try:
        rows = fetch_all(query, (limit,))
    except pyodbc.Error:
        raise HTTPException(
            status_code=503,
            detail="Analytics database is temporarily unavailable.",
        ) from None

    return [
        PlaylistPerformanceItem(
            activity_date=row["ActivityDate"],
            playlist_id=row["PlaylistID"],
            playlist_name=row["PlaylistName"],
            stream_count=row["StreamCount"],
            unique_listener_count=row["UniqueListenerCount"],
            completed_stream_count=row["CompletedStreamCount"],
            skipped_stream_count=row["SkippedStreamCount"],
            completion_rate_percent=row["CompletionRatePercent"],
            skip_rate_percent=row["SkipRatePercent"],
            latest_event_at=row["LatestEventAt"],
        )
        for row in rows
    ]

@router.get(
    "/genres",
    response_model=list[GenreEngagementItem],
    summary="Get genre streaming engagement",
)
def get_genre_engagement(
    limit: Annotated[
        int,
        Query(
            ge=1,
            le=100,
            description="Maximum number of records returned",
        ),
    ] = 20,
) -> list[GenreEngagementItem]:
    query = """
        SELECT TOP (?)
            ActivityDate,
            Genre,
            StreamCount,
            UniqueListenerCount,
            CompletedStreamCount,
            SkippedStreamCount,
            CompletionRatePercent,
            SkipRatePercent,
            LatestEventAt
        FROM analytics.vw_CopilotGenreEngagement
        ORDER BY ActivityDate DESC, StreamCount DESC, Genre ASC;
    """

    try:
        rows = fetch_all(query, (limit,))
    except pyodbc.Error:
        raise HTTPException(
            status_code=503,
            detail="Analytics database is temporarily unavailable.",
        ) from None

    return [
        GenreEngagementItem(
            activity_date=row["ActivityDate"],
            genre=row["Genre"],
            stream_count=row["StreamCount"],
            unique_listener_count=row["UniqueListenerCount"],
            completed_stream_count=row["CompletedStreamCount"],
            skipped_stream_count=row["SkippedStreamCount"],
            completion_rate_percent=row["CompletionRatePercent"],
            skip_rate_percent=row["SkipRatePercent"],
            latest_event_at=row["LatestEventAt"],
        )
        for row in rows
    ]