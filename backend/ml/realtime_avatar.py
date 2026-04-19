"""Real-time avatar streaming with WebSocket support and live lip-sync"""

import os
import asyncio
import aiohttp
import logging

logger = logging.getLogger(__name__)


class RealtimeAvatarStreamer:
    """
    Manages real-time avatar video generation and streaming via D-ID API.
    """

    BASE_URL = "https://api.d-id.com"

    def __init__(self, api_key: str):
        if not api_key or not isinstance(api_key, str):
            raise ValueError("D-ID API key is required")

        self.api_key = api_key
        self.session_id = None
        self.stream_id = None
        self.session_info = None
        self._aio_session = None

    async def _get_aio_session(self):
        """Get or create an aiohttp ClientSession."""
        if self._aio_session is None or self._aio_session.closed:
            self._aio_session = aiohttp.ClientSession(
                headers={
                    "Authorization": f"Basic {self.api_key}",
                    "Content-Type": "application/json",
                }
            )
        return self._aio_session

    async def start_stream(self, source_image_url: str):
        """
        Starts a new streaming session with D-ID.

        Args:
            source_image_url: URL of the avatar image.
        """
        session = await self._get_aio_session()
        url = f"{self.BASE_URL}/talks/streams"

        payload = {
            "source_url": source_image_url,
            "driver_url": "bank://lively",
            "config": {
                "stitch": True,
            },
        }

        try:
            async with session.post(url, json=payload) as response:
                response.raise_for_status()
                self.session_info = await response.json()

                self.stream_id = self.session_info.get("id")
                self.session_id = self.session_info.get("session_id")

                logger.info(f"Started D-ID stream: {self.stream_id}")
                return self.session_info

        except aiohttp.ClientError as e:
            logger.error(f"Failed to start D-ID stream: {e}")
            return None

    async def send_audio(self, audio_chunk: bytes):
        """
        Sends an audio chunk to the D-ID stream.

        Args:
            audio_chunk: Bytes of the audio data.
        """
        if not self.stream_id or not self.session_id:
            logger.error("Stream not started. Cannot send audio.")
            return

        session = await self._get_aio_session()
        url = f"{self.BASE_URL}/talks/streams/{self.stream_id}"

        payload = {
            "audio_chunk": audio_chunk,
            "session_id": self.session_id,
        }

        try:
            async with session.post(url, json=payload) as response:
                response.raise_for_status()
        except aiohttp.ClientError as e:
            logger.error(f"Failed to send audio to D-ID stream: {e}")

    async def send_text(self, text_input: str):
        """
        Sends text to be synthesized into speech and streamed.

        Args:
            text_input: The text to be spoken by the avatar.
        """
        if not self.stream_id or not self.session_id:
            logger.error("Stream not started. Cannot send text.")
            return

        session = await self._get_aio_session()
        url = f"{self.BASE_URL}/talks/streams/{self.stream_id}"

        payload = {
            "script": {
                "type": "text",
                "input": text_input,
                "provider": {
                    "type": "microsoft",
                    "voice_id": "en-US-JennyNeural",
                },
            },
            "config": {
                "result_format": "mp4",
            },
            "session_id": self.session_id,
        }

        try:
            async with session.post(url, json=payload) as response:
                response.raise_for_status()
                logger.info("Sent text to D-ID stream for synthesis.")
        except aiohttp.ClientError as e:
            logger.error(f"Failed to send text to D-ID stream: {e}")

    async def close_stream(self):
        """Closes the D-ID streaming session."""
        if not self.stream_id:
            logger.warning("Stream not started or already closed.")
            return

        session = await self._get_aio_session()
        url = f"{self.BASE_URL}/talks/streams/{self.stream_id}"

        try:
            async with session.delete(url, json={"session_id": self.session_id}) as response:
                response.raise_for_status()
                logger.info(f"Closed D-ID stream with ID: {self.stream_id}")
        except aiohttp.ClientError as e:
            logger.error(f"Failed to close D-ID stream: {e}")
        finally:
            self.stream_id = None
            self.session_id = None
            self.session_info = None
            await self.close_session()

    async def close_session(self):
        """Close the aiohttp session."""
        if self._aio_session and not self._aio_session.closed:
            await self._aio_session.close()
            self._aio_session = None
            logger.info("AIOHTTP session closed.")


# Singleton instance
_realtime_streamer = None

def get_realtime_streamer(avatar_face_path: str = None) -> RealtimeAvatarStreamer:
    """Get or create realtime streamer singleton"""
    global _realtime_streamer
    if _realtime_streamer is None and avatar_face_path:
        _realtime_streamer = RealtimeAvatarStreamer(avatar_face_path)
    return _realtime_streamer
