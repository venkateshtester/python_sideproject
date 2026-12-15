"""Comprehensive examples covering all core Object-Oriented Programming (OOP) concepts in Python."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


# =============================================================================
# 1. ABSTRACTION (Abstract Base Class & @abstractmethod)
# =============================================================================
class PaymentMethod(ABC):
    """Abstract base class defining a contract for all payment methods."""

    @abstractmethod
    def pay(self, amount: float) -> str:
        """Process a payment and return a confirmation message."""


# =============================================================================
# 2. CLASS, OBJECT, ENCAPSULATION, PROPERTIES, CLASS & STATIC METHODS
# =============================================================================
class BankAccount:
    """Demonstrates class/instance attributes, encapsulation, @property, @classmethod, @staticmethod."""

    bank_name = "Python National Bank"  # Class attribute (shared across all instances)

    def __init__(self, owner: str, balance: float = 0.0) -> None:
        self.owner = owner  # Public attribute
        self._account_type = "Checking"  # Protected by convention (single underscore)
        self.__balance = 0.0  # Private via name mangling (double underscore)
        self.balance = balance  # Uses the @balance.setter for validation

    @property
    def balance(self) -> float:
        """Getter for the private __balance attribute."""
        return self.__balance

    @balance.setter
    def balance(self, amount: float) -> None:
        """Setter with validation to prevent negative balances."""
        if amount < 0:
            raise ValueError("Balance cannot be negative.")
        self.__balance = amount

    def deposit(self, amount: float) -> float:
        """Instance method operating on `self`."""
        if not self.is_valid_amount(amount):
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        return self.__balance

    def withdraw(self, amount: float) -> float:
        """Instance method with business-rule validation."""
        if not self.is_valid_amount(amount):
            raise ValueError("Withdrawal amount must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient funds.")
        self.__balance -= amount
        return self.__balance

    @classmethod
    def from_string(cls, data: str) -> BankAccount:
        """Class method acting as an alternative constructor (e.g. 'Alice:500')."""
        owner, raw_balance = data.split(":")
        return cls(owner=owner.strip(), balance=float(raw_balance))

    @staticmethod
    def is_valid_amount(amount: float) -> bool:
        """Static method: utility helper that needs neither `self` nor `cls`."""
        return amount > 0

    def __str__(self) -> str:
        return f"BankAccount(owner={self.owner!r}, balance=${self.__balance:.2f})"


# =============================================================================
# 3. INHERITANCE & METHOD OVERRIDING (using super())
# =============================================================================
class SavingsAccount(BankAccount):
    """Inherits from BankAccount and adds interest calculation."""

    def __init__(self, owner: str, balance: float = 0.0, interest_rate: float = 0.03) -> None:
        super().__init__(owner, balance)  # Call parent __init__
        self._account_type = "Savings"
        self.interest_rate = interest_rate

    def apply_interest(self) -> float:
        interest = self.balance * self.interest_rate
        return self.deposit(interest)

    def __str__(self) -> str:
        return (
            f"SavingsAccount(owner={self.owner!r}, "
            f"balance=${self.balance:.2f}, rate={self.interest_rate:.0%})"
        )


# =============================================================================
# 4. MULTIPLE INHERITANCE & MRO (Method Resolution Order)
# =============================================================================
class LoggerMixin:
    def log(self, message: str) -> str:
        return f"[LOG] {message}"


class TimestampMixin:
    def tag(self) -> str:
        return "[2026]"


class AuditService(LoggerMixin, TimestampMixin):
    """Combines multiple mixins; Python resolves methods via C3 linearization (MRO)."""

    def record(self, action: str) -> str:
        return f"{self.tag()} {self.log(action)}"


# =============================================================================
# 5. POLYMORPHISM (Subtypes + Duck Typing)
# =============================================================================
class CreditCard(PaymentMethod):
    def __init__(self, card_last4: str) -> None:
        self.card_last4 = card_last4

    def pay(self, amount: float) -> str:
        return f"Paid ${amount:.2f} using Credit Card ending in {self.card_last4}"


class UPIPayment(PaymentMethod):
    def __init__(self, upi_id: str) -> None:
        self.upi_id = upi_id

    def pay(self, amount: float) -> str:
        return f"Paid ${amount:.2f} via UPI ({self.upi_id})"


class CashOnDelivery:
    """Does NOT inherit from PaymentMethod, but still works via duck typing."""

    def pay(self, amount: float) -> str:
        return f"Scheduled ${amount:.2f} Cash on Delivery"


def checkout(payment: PaymentMethod | CashOnDelivery, total: float) -> str:
    """Polymorphic function: works with any object that implements `.pay(amount)`."""
    return payment.pay(total)


# =============================================================================
# 6. DUNDER (MAGIC) METHODS & OPERATOR OVERLOADING
# =============================================================================
class Cart:
    """Demonstrates __len__, __eq__, __add__, __repr__, and __str__."""

    def __init__(self, items: list[str] | None = None) -> None:
        self.items = list(items) if items else []

    def __len__(self) -> int:
        return len(self.items)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Cart):
            return NotImplemented
        return self.items == other.items

    def __add__(self, other: Cart) -> Cart:
        if not isinstance(other, Cart):
            return NotImplemented
        return Cart(self.items + other.items)

    def __repr__(self) -> str:
        return f"Cart(items={self.items!r})"

    def __str__(self) -> str:
        return f"Cart with {len(self)} item(s): {', '.join(self.items)}"


# =============================================================================
# 7. COMPOSITION ("has-a") & DATACLASS
# =============================================================================
@dataclass
class Product:
    """@dataclass auto-generates __init__, __repr__, and __eq__."""

    name: str
    price: float


class Order:
    """Demonstrates composition: an Order *has* Products and a PaymentMethod."""

    def __init__(self, products: list[Product], payment_method: PaymentMethod) -> None:
        self.products = products
        self.payment_method = payment_method

    def total(self) -> float:
        return sum(p.price for p in self.products)

    def place_order(self) -> str:
        return self.payment_method.pay(self.total())


if __name__ == "__main__":
    print("--- 1 & 2. Class, Encapsulation, Properties, Class/Static Methods ---")
    acc = BankAccount.from_string("Alice:100")
    acc.deposit(50)
    acc.withdraw(30)
    print(f"Bank: {BankAccount.bank_name}")
    print(acc)

    print("\n--- 3. Inheritance & super() ---")
    savings = SavingsAccount("Bob", balance=1000, interest_rate=0.05)
    savings.apply_interest()
    print(savings)

    print("\n--- 4. Multiple Inheritance & MRO ---")
    audit = AuditService()
    print(audit.record("User logged in"))
    print("MRO:", [cls.__name__ for cls in AuditService.mro()])

    print("\n--- 5. Abstraction & Polymorphism ---")
    for method in (CreditCard("4242"), UPIPayment("alice@upi"), CashOnDelivery()):
        print(checkout(method, 49.99))

    print("\n--- 6. Dunder Methods & Operator Overloading ---")
    cart1 = Cart(["Book", "Pen"])
    cart2 = Cart(["Notebook"])
    combined = cart1 + cart2
    print(combined)
    print("Equal?", cart1 == Cart(["Book", "Pen"]))

    print("\n--- 7. Composition & @dataclass ---")
    order = Order(
        products=[Product("Keyboard", 79.99), Product("Mouse", 29.99)],
        payment_method=CreditCard("1234"),
    )
    print(order.place_order())
