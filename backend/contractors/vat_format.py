import re

EU_COUNTRIES = {
    "AT", "BE", "BG", "CY", "CZ", "DE", "DK", "EE", "EL", "ES", "FI", "FR", "HR", "HU",
    "IE", "IT", "LT", "LU", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI", "SK", "XI",
}

NUMBER_RULE = re.compile(r"^[0-9A-Z+*]{2,12}$")


class VatFormatError(ValueError):
    pass


def split_vat_id(raw: str) -> tuple[str, str]:
    cleaned = re.sub(r"[\s.\-]", "", raw or "").upper()
    if len(cleaned) < 4:
        raise VatFormatError("VAT id is too short")

    country, number = cleaned[:2], cleaned[2:]
    if country == "GR":
        country = "EL"
    if country == "CH":
        raise VatFormatError("Switzerland is not in the EU, VIES does not check Swiss numbers")
    if country not in EU_COUNTRIES:
        raise VatFormatError(f"Unknown EU country code '{country}'")
    if not NUMBER_RULE.match(number):
        raise VatFormatError("VAT number contains invalid characters or has wrong length")
    return country, number
