from collections.abc import Mapping
from dataclasses import dataclass
from os import environ


_UNSET = object()


@dataclass(frozen=True)
class Invoice:
    account_id: str
    amount_cents: int


def parse_invoice(record) -> Invoice:
    if not isinstance(record, Mapping):
        raise ValueError("invoice must be a mapping")
    account = record.get("account_id")
    amount = record.get("amount_cents")
    if not isinstance(account, str) or not account:
        raise ValueError("account_id must be nonempty")
    if type(amount) is not int or amount <= 0:
        raise ValueError("amount_cents must be positive")
    return Invoice(account, amount)


def _attempt_count(attempts):
    if attempts is _UNSET:
        try:
            attempts = int(environ.get("INVOICE_DISPATCH_ATTEMPTS", "2"))
        except ValueError as exc:
            raise ValueError("INVOICE_DISPATCH_ATTEMPTS must be a positive integer") from exc
    if type(attempts) is not int or attempts < 1:
        raise ValueError("attempts must be a positive integer")
    return attempts


def send_invoice(invoice: Invoice, provider, attempts):
    request = {"account_id": invoice.account_id, "amount_cents": invoice.amount_cents}
    for attempt in range(attempts):
        try:
            return provider(request)
        except TimeoutError:
            if attempt == attempts - 1:
                raise


def dispatch(record, provider, *, attempts=_UNSET):
    attempts = _attempt_count(attempts)
    return send_invoice(parse_invoice(record), provider, attempts)


def dispatch_batch(records, provider, *, attempts=_UNSET):
    attempts = _attempt_count(attempts)
    receipts, rejected = [], []
    for position, record in enumerate(records):
        try:
            invoice = parse_invoice(record)
        except ValueError:
            rejected.append(position)
            continue
        receipts.append(send_invoice(invoice, provider, attempts))
    return {"receipts": receipts, "rejected": rejected}
