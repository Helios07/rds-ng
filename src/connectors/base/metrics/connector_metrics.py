"""Prometheus metrics for rds-ng connectors."""

import prometheus_client

_REGISTRY = prometheus_client.CollectorRegistry()

_LAST_ANNOUNCE = prometheus_client.Gauge(
    "rds_connector_last_announce_timestamp",
    "Unix timestamp of the last announce received for the connector",
    ["connector", "name"],
    registry=_REGISTRY,
)

_ANNOUNCES = prometheus_client.Counter(
    "rds_connector_announces_total",
    "Total number of announces received for the connector",
    ["connector", "name"],
    registry=_REGISTRY,
)

_CONNECTED = prometheus_client.Gauge(
    "rds_connector_connected",
    "Whether the connector is currently connected (1) or not (0)",
    ["connector", "name"],
    registry=_REGISTRY,
)


class ConnectorMetrics:
    """Collect and expose Prometheus metrics for a connector."""

    @classmethod
    def initialize(cls, connector_id: str, name: str) -> None:
        """Ensure the metric series for the connector exist."""
        _LAST_ANNOUNCE.labels(connector_id, name)
        _ANNOUNCES.labels(connector_id, name)
        _CONNECTED.labels(connector_id, name)

    @classmethod
    def record_announce(cls, connector_id: str, name: str, timestamp: float) -> None:
        """Record an announce received for the connector."""
        _LAST_ANNOUNCE.labels(connector_id, name).set(timestamp)
        _ANNOUNCES.labels(connector_id, name).inc()

    @classmethod
    def set_connected(cls, connector_id: str, name: str, connected: bool) -> None:
        """Set the connected state for the connector."""
        _CONNECTED.labels(connector_id, name).set(1 if connected else 0)

    @classmethod
    def render(cls) -> bytes:
        """Render the collected metrics in the Prometheus exposition format."""
        return prometheus_client.generate_latest(_REGISTRY)
