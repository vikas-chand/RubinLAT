"""Protected on-demand clock validation, before any preparation or fitting."""
import re
from decimal import Decimal
from astropy.time import Time
from engine.fetch import mjd_to_met
from engine.pipeline_common import ConfigError


def user_time(value):
    try:
        if value.startswith('met:'):
            token=value[4:];t0=float(token)
            if not float('-inf')<t0<float('inf'): raise ValueError('nonfinite MET')
            return t0,float(Decimal('0.5')*Decimal(10)**Decimal(token).as_tuple().exponent)
        if not re.search(r'[T ]\d{2}:\d{2}',value):
            raise ConfigError('Date-only --t0 is ambiguous; supply a UTC time including hours and minutes or met:SECONDS')
        seconds=re.search(r'[T ]\d{2}:\d{2}:(\d{2}(?:\.\d+)?)',value)
        precision=float(Decimal('0.5')*Decimal(10)**Decimal(seconds[1]).as_tuple().exponent) if seconds else 60.
        return mjd_to_met(float(Time(value,scale='utc').mjd)),precision
    except ConfigError: raise
    except Exception as exc: raise ConfigError('Invalid --t0; supply an ISO UTC time or met:SECONDS') from exc
