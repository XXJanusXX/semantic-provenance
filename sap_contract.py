"""Frozen SAP contracts and method-pluggable endpoint execution.

This module never chooses a statistical test or estimand. Those choices must
be declared in an approved plan before execution.
"""
from __future__ import annotations

import math
from collections.abc import Callable, Mapping, Sequence
from dataclasses import asdict, dataclass
from enum import StrEnum
from typing import Any

from semantic_provenance import sha256_digest


class SAPStatus(StrEnum):
    DRAFT = "DRAFT"
    FROZEN = "FROZEN"


@dataclass(frozen=True, slots=True)
class EndpointSpec:
    endpoint_id: str
    hypothesis_id: str
    role: str
    estimand: str
    population: str
    analysis_method: str
    missing_data_rule: str
    multiplicity_family: str
    alpha: float = 0.05
    confidence_level: float = 0.95


@dataclass(frozen=True, slots=True)
class StatisticalAnalysisPlan:
    schema_version: str
    plan_id: str
    version: str
    status: SAPStatus
    endpoints: tuple[EndpointSpec, ...]
    multiplicity_method: str
    approval_reference: str | None
    frozen_at: str | None
    plan_digest: str | None


@dataclass(frozen=True, slots=True)
class EndpointStatistic:
    endpoint_id: str
    n: int
    estimate: float
    confidence_interval: tuple[float, float]
    p_value: float
    method: str
    details: Mapping[str, Any]


@dataclass(frozen=True, slots=True)
class AnalysisReport:
    plan_digest: str
    results: tuple[EndpointStatistic, ...]
    adjusted_p_values: Mapping[str, float]
    multiplicity_method: str


AnalysisMethod = Callable[[Sequence[Any], EndpointSpec], EndpointStatistic]


def create_sap_plan(
    *,
    plan_id: str,
    version: str,
    endpoints: Sequence[EndpointSpec],
    multiplicity_method: str = "HOLM",
) -> StatisticalAnalysisPlan:
    if not plan_id.strip() or not version.strip():
        raise ValueError("plan_id and version must be non-empty")
    if multiplicity_method not in {"NONE", "BONFERRONI", "HOLM"}:
        raise ValueError("multiplicity_method must be NONE, BONFERRONI or HOLM")
    items = tuple(endpoints)
    ids = [item.endpoint_id for item in items]
    if not items or len(ids) != len(set(ids)):
        raise ValueError("SAP must contain unique endpoint IDs")
    if sum(item.role == "PRIMARY" for item in items) != 1:
        raise ValueError("SAP must declare exactly one primary endpoint")
    for item in items:
        required = (
            item.endpoint_id, item.hypothesis_id, item.estimand, item.population,
            item.analysis_method, item.missing_data_rule, item.multiplicity_family,
        )
        if not all(isinstance(value, str) and value.strip() for value in required):
            raise ValueError("every endpoint requires complete estimand and analysis metadata")
        if item.role not in {"PRIMARY", "SECONDARY", "EXPLORATORY"}:
            raise ValueError("endpoint role is invalid")
        if not 0 < item.alpha < 1 or not 0 < item.confidence_level < 1:
            raise ValueError("alpha and confidence_level must be between zero and one")
    return StatisticalAnalysisPlan(
        "0.1.0", plan_id, version, SAPStatus.DRAFT, items,
        multiplicity_method, None, None, None,
    )


def freeze_sap_plan(
    plan: StatisticalAnalysisPlan,
    *,
    approval_reference: str,
    frozen_at: str,
) -> StatisticalAnalysisPlan:
    """Freeze the declared SAP payload; this does not authenticate approval.\n\n    ``approval_reference`` is a traceability pointer only. The referenced\n    institutional/protocol-owner decision and execution authorization must be\n    independently verified by the controlled release workflow.\n    """
    if plan.status is not SAPStatus.DRAFT:
        raise ValueError("only a DRAFT SAP can be frozen")
    if not approval_reference.strip() or not frozen_at.strip():
        raise ValueError("approval_reference and frozen_at are required")
    payload = {
        "schema_version": plan.schema_version,
        "plan_id": plan.plan_id,
        "version": plan.version,
        "status": SAPStatus.FROZEN.value,
        "endpoints": [asdict(item) for item in plan.endpoints],
        "multiplicity_method": plan.multiplicity_method,
        "approval_reference": approval_reference,
        "frozen_at": frozen_at,
    }
    return StatisticalAnalysisPlan(
        plan.schema_version, plan.plan_id, plan.version, SAPStatus.FROZEN,
        plan.endpoints, plan.multiplicity_method, approval_reference,
        frozen_at, sha256_digest(payload),
    )


def verify_frozen_sap_plan(plan: StatisticalAnalysisPlan) -> bool:
    """Verify payload integrity and declared freeze fields, not approval authenticity."""
    if (
        plan.status is not SAPStatus.FROZEN
        or not plan.approval_reference
        or not plan.frozen_at
        or not plan.plan_digest
    ):
        return False
    payload = {
        "schema_version": plan.schema_version,
        "plan_id": plan.plan_id,
        "version": plan.version,
        "status": SAPStatus.FROZEN.value,
        "endpoints": [asdict(item) for item in plan.endpoints],
        "multiplicity_method": plan.multiplicity_method,
        "approval_reference": plan.approval_reference,
        "frozen_at": plan.frozen_at,
    }
    return sha256_digest(payload) == plan.plan_digest


def adjust_p_values(values: Mapping[str, float], *, method: str) -> dict[str, float]:
    """Adjust p-values within one declared multiplicity family."""
    if method not in {"NONE", "BONFERRONI", "HOLM"}:
        raise ValueError("unsupported multiplicity method")
    if any(not math.isfinite(value) or not 0 <= value <= 1 for value in values.values()):
        raise ValueError("p-values must be finite and between zero and one")
    if method == "NONE":
        return dict(values)
    count = len(values)
    if method == "BONFERRONI":
        return {key: min(1.0, value * count) for key, value in values.items()}
    ordered = sorted(values.items(), key=lambda item: item[1])
    adjusted: dict[str, float] = {}
    running = 0.0
    for index, (key, value) in enumerate(ordered):
        running = max(running, min(1.0, value * (count - index)))
        adjusted[key] = running
    return adjusted


def run_sap_analysis(
    plan: StatisticalAnalysisPlan,
    *,
    observations: Mapping[str, Sequence[Any]],
    methods: Mapping[str, AnalysisMethod],
) -> AnalysisReport:
    """Execute only frozen endpoints using exactly the method named in the SAP."""
    if not verify_frozen_sap_plan(plan):
        raise ValueError("analysis requires a valid frozen SAP with approval reference")
    raw_results: list[EndpointStatistic] = []
    for endpoint in plan.endpoints:
        if endpoint.endpoint_id not in observations:
            raise ValueError(f"missing observations for endpoint {endpoint.endpoint_id}")
        method = methods.get(endpoint.analysis_method)
        if method is None:
            raise ValueError(f"analysis method is not registered: {endpoint.analysis_method}")
        endpoint_observations = observations[endpoint.endpoint_id]
        if not endpoint_observations:
            raise ValueError(f"observations for endpoint {endpoint.endpoint_id} must be non-empty")
        result = method(endpoint_observations, endpoint)
        if result.endpoint_id != endpoint.endpoint_id or result.method != endpoint.analysis_method:
            raise ValueError("analysis result does not match the SAP endpoint/method")
        if result.n != len(endpoint_observations) or result.n < 1:
            raise ValueError("analysis method sample size must match the supplied observations")
        lower, upper = result.confidence_interval
        numeric_values = (result.estimate, lower, upper, result.p_value)
        if not all(math.isfinite(value) for value in numeric_values):
            raise ValueError("analysis method returned non-finite statistical output")
        if not 0 <= result.p_value <= 1:
            raise ValueError("analysis method returned an invalid p-value")
        if lower > upper:
            raise ValueError("analysis method returned an invalid confidence interval")
        if not isinstance(result.details, Mapping):
            raise ValueError("analysis method details must be a mapping")
        raw_results.append(result)

    adjusted: dict[str, float] = {}
    families: dict[str, dict[str, float]] = {}
    for endpoint, result in zip(plan.endpoints, raw_results, strict=True):
        families.setdefault(endpoint.multiplicity_family, {})[endpoint.endpoint_id] = result.p_value
    for family_values in families.values():
        adjusted.update(adjust_p_values(family_values, method=plan.multiplicity_method))
    return AnalysisReport(
        plan.plan_digest or "", tuple(raw_results), adjusted, plan.multiplicity_method
    )


__all__ = [
    "AnalysisReport", "EndpointSpec", "EndpointStatistic", "SAPStatus",
    "StatisticalAnalysisPlan", "adjust_p_values", "create_sap_plan",
    "freeze_sap_plan", "run_sap_analysis", "verify_frozen_sap_plan",
]
