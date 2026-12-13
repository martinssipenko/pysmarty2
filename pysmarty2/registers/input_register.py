"""Input Register."""

from .baseregister import BaseRegister


class InputRegister(BaseRegister):
    """Smarty Input Register."""

    def __init__(self, **kwargs):
        super().__init__(register_type='input_register', **kwargs)
        self.multiplier = kwargs.get('MULTIPLIER')
        self.unit_of_mesurement = kwargs.get('UNIT_OF_MESUREMENT')
        self.signed = kwargs.get('SIGNED', False)

    @property
    def value(self):
        """Register state as a signed 16-bit value if SIGNED, with multiplier."""
        if self.state is None:
            return None
        value = self.state
        if self.signed and value >= 0x8000:
            value -= 0x10000
        if self.multiplier is None:
            return value
        return round(value * self.multiplier, 2)

    @property
    def state_name(self):
        """Register State Name."""
        return self._states.get(str(self.state))

    def update_state(self):
        """Read Register."""
        res = self._connection.client.read_input_registers(
            self.addr, device_id=self._connection.device_id)
        if not res.isError():
            self.state = res.registers[0]
