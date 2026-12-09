from collections.abc import Mapping
from os import environ


_UNSET = object()


def _attempt_count(attempts):
    if attempts is _UNSET:
        try:
            attempts = int(environ.get("INVOICE_DISPATCH_ATTEMPTS", "2"))
        except ValueError as exc:
            raise ValueError("INVOICE_DISPATCH_ATTEMPTS must be a positive integer") from exc
    if type(attempts) is not int or attempts < 1:
        raise ValueError("attempts must be a positive integer")
    return attempts


def _request(record):
    if not isinstance(record, Mapping):
        raise ValueError("invoice must be a mapping")
    account = record.get("account_id")
    amount = record.get("amount_cents")
    if not isinstance(account, str) or not account:
        raise ValueError("account_id must be nonempty")
    if type(amount) is not int or amount <= 0:
        raise ValueError("amount_cents must be positive")
    return {"account_id": account, "amount_cents": amount}


def dispatch(record, provider, *, attempts=_UNSET):
    attempts = _attempt_count(attempts)
    request = _request(record)
    for attempt in range(attempts):
        try:
            return provider(request)
        except TimeoutError:
            if attempt == attempts - 1:
                raise


def dispatch_batch(records, provider, *, attempts=_UNSET):
    attempts = _attempt_count(attempts)
    receipts, rejected = [], []
    for position, record in enumerate(records):
        # Validate separately so a provider's ValueError is not a record rejection.
        try:
            request = _request(record)
        except ValueError:
            rejected.append(position)
            continue
        receipts.append(dispatch(request, provider, attempts=attempts))
    return {"receipts": receipts, "rejected": rejected}
