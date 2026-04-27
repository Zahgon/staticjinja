from __future__ import annotations

import logging
import typing
from pathlib import Path

from jinja2 import TemplateError

if typing.TYPE_CHECKING:
    # recursive imports
    from .staticjinja import Site
    from .types import FilePath


logger = logging.getLogger(__name__)


class Reloader:
    """
    Watches ``site.searchpath`` for changes and re-renders any changed
    Templates.

    :param site:
        A :class:`Site <Site>` object.

    """

    def __init__(self, site: Site) -> None:
        self.site = site

    @property
    def searchpath(self) -> FilePath:
        pass

    def should_handle(self, event_type: str, filename: FilePath) -> bool:
        """Check if an event should be handled.

        An event should be handled if a file was created or modified, and
        still exists.

        :param event_type: a string, representing the type of event

        :param filename: the path to the file that triggered the event.
        """
        pass

    def event_handler(self, event_type: str, src_path: FilePath) -> None:
        """Re-render templates if they are modified.

        :param event_type: a string, representing the type of event

        :param src_path: the absolute path to the file that triggered the event.
        """
        pass

    def watch(self) -> None:
        """Watch and reload modified templates."""
        from staticjinja import _easywatch

        logger.info("Watching '%s' for changes...", self.searchpath)
        logger.info("Press Ctrl+C to stop.")
        _easywatch.watch(self.searchpath, self.event_handler)
