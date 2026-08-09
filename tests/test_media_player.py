"""Tests for the Alexa media player platform."""

from homeassistant.components.media_player.const import MediaPlayerEntityFeature

from custom_components.alexa_media.media_player import SUPPORT_ALEXA


def test_supports_media_announce():
    """Test Alexa media players advertise announcement playback."""
    assert SUPPORT_ALEXA & MediaPlayerEntityFeature.MEDIA_ANNOUNCE
