"""Data models for the levequest tracker."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class Delivery:
    """A single levequest delivery turn-in."""

    item: str
    quantity: int
    delivered: bool = False
    delivered_at: str | None = None

    def mark_delivered(self) -> None:
        self.delivered = True
        self.delivered_at = datetime.now(timezone.utc).isoformat()

    def to_dict(self) -> dict:
        return {
            "item": self.item,
            "quantity": self.quantity,
            "delivered": self.delivered,
            "delivered_at": self.delivered_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Delivery":
        return cls(
            item=data["item"],
            quantity=int(data["quantity"]),
            delivered=bool(data.get("delivered", False)),
            delivered_at=data.get("delivered_at"),
        )


@dataclass
class Reward:
    """A levequest reward."""

    kind: str  # "scrip" or "gil"
    amount: int
    claimed: bool = False
    claimed_at: str | None = None

    def claim(self) -> None:
        self.claimed = True
        self.claimed_at = datetime.now(timezone.utc).isoformat()

    def to_dict(self) -> dict:
        return {
            "kind": self.kind,
            "amount": self.amount,
            "claimed": self.claimed,
            "claimed_at": self.claimed_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Reward":
        return cls(
            kind=data["kind"],
            amount=int(data["amount"]),
            claimed=bool(data.get("claimed", False)),
            claimed_at=data.get("claimed_at"),
        )


@dataclass
class Levequest:
    """A tracked levequest with allowance usage and deliveries."""

    name: str
    job: str
    level: int
    allowances_total: int
    allowances_used: int = 0
    deliveries: list[Delivery] = field(default_factory=list)
    rewards: list[Reward] = field(default_factory=list)
    completed: bool = False
    completed_at: str | None = None
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

    @property
    def allowances_remaining(self) -> int:
        return max(self.allowances_total - self.allowances_used, 0)

    @property
    def all_deliveries_done(self) -> bool:
        return len(self.deliveries) > 0 and all(d.delivered for d in self.deliveries)

    def use_allowance(self, count: int = 1) -> None:
        if count < 0:
            raise ValueError("allowance count must be non-negative")
        self.allowances_used += count
        if self.allowances_used > self.allowances_total:
            self.allowances_used = self.allowances_total

    def add_delivery(self, item: str, quantity: int) -> Delivery:
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        delivery = Delivery(item=item, quantity=quantity)
        self.deliveries.append(delivery)
        return delivery

    def mark_complete(self) -> None:
        if not self.all_deliveries_done:
            raise ValueError("cannot complete a levequest with undelivered items")
        self.completed = True
        self.completed_at = datetime.now(timezone.utc).isoformat()

    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "job": self.job,
            "level": self.level,
            "allowances_total": self.allowances_total,
            "allowances_used": self.allowances_used,
            "deliveries": [d.to_dict() for d in self.deliveries],
            "rewards": [r.to_dict() for r in self.rewards],
            "completed": self.completed,
            "completed_at": self.completed_at,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Levequest":
        return cls(
            name=data["name"],
            job=data["job"],
            level=int(data["level"]),
            allowances_total=int(data["allowances_total"]),
            allowances_used=int(data.get("allowances_used", 0)),
            deliveries=[Delivery.from_dict(d) for d in data.get("deliveries", [])],
            rewards=[Reward.from_dict(r) for r in data.get("rewards", [])],
            completed=bool(data.get("completed", False)),
            completed_at=data.get("completed_at"),
            created_at=data.get(
                "created_at", datetime.now(timezone.utc).isoformat()
            ),
        )


@dataclass
class Tracker:
    """Collection of tracked levequests."""

    levequests: list[Levequest] = field(default_factory=list)

    def add(self, levequest: Levequest) -> None:
        self.levequests.append(levequest)

    def find(self, name: str) -> Levequest | None:
        for lv in self.levequests:
            if lv.name.lower() == name.lower():
                return lv
        return None

    def remove(self, name: str) -> bool:
        for i, lv in enumerate(self.levequests):
            if lv.name.lower() == name.lower():
                del self.levequests[i]
                return True
        return False

    def total_allowances_used(self) -> int:
        return sum(lv.allowances_used for lv in self.levequests)

    def pending(self) -> list[Levequest]:
        return [lv for lv in self.levequests if not lv.completed]

    def completed(self) -> list[Levequest]:
        return [lv for lv in self.levequests if lv.completed]

    def to_dict(self) -> dict:
        return {"levequests": [lv.to_dict() for lv in self.levequests]}

    @classmethod
    def from_dict(cls, data: dict) -> "Tracker":
        return cls(
            levequests=[Levequest.from_dict(lv) for lv in data.get("levequests", [])]
        )
