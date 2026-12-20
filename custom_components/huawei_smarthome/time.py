"""Native HA time entities for minute-resolution schedules."""

from datetime import time

from homeassistant.components.time import TimeEntity
from homeassistant.exceptions import HomeAssistantError

from .entity_helpers import AdapterEntityMixin, iter_specs


async def async_setup_entry(hass, entry, async_add_entities):
    async_add_entities(
        HuaweiAdapterTime(context, spec)
        for context, spec in iter_specs(entry.runtime_data, "time")
    )


class HuaweiAdapterTime(AdapterEntityMixin, TimeEntity):
    def __init__(self, context, spec):
        self._init_adapter_entity(context, spec)

    @property
    def native_value(self) -> time | None:
        return self._state_value("native_value")

    async def async_set_value(self, value: time) -> None:
        if value.second or value.microsecond or value.tzinfo is not None:
            raise HomeAssistantError("唤醒时间仅支持本地时间，秒数请设为 0")
        await self._run_action("set_value", {"value": value})
