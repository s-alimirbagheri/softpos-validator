

ERRORS = {
    "E_EMPTY_KEY": {
        "message": "Empty key exists in transaction",
        "severity": "P0",
        "owner": "Data",
        "layer": "schema",
        "test_type":'SMOKE'
    },
    "E_DUPLICATE_KEY": {
        "message": "Duplicate key detected after normalization",
        "severity": "P0",
        "owner": "Data",
        "layer": "schema",
        "test_type":'SMOKE'
    },
    "E_EXTRA_KEYS": {
        "message": "Transaction has extra keys",
        "severity": "P2",
        "owner": "Data",
        "layer": "schema",
        "test_type":'SMOKE'
    },
    "E_MISSING_KEYS": {
        "message": "Transaction is missing required keys",
        "severity": "P0",
        "owner": "Data",
        "layer": "schema",
        "test_type":'REGRESSION'
    },
    "E_ID_NONE": {
    "message": "ID is None",
    "severity": "P0",
    "owner": "Client",
    "layer": "schema",
    "test_type": "SMOKE"
    },
    "E_ID_EMPTY": {
    "message": "ID is empty or whitespace",
    "severity": "P0",
    "owner": "Client",
    "layer": "schema",
    "test_type": "SMOKE"
    },

    "E_INVALID_ID": {
        "message": "ID is not a valid positive integer",
        "severity": "P0",
        "owner": "Client",
        "layer": "parsing",
        "test_type":'REGRESSION'
    },
    "E_ID_NOT_NUMBER": {
    "message": "ID is not a valid integer",
    "severity": "P0",
    "owner": "Client",
    "layer": "parsing",
    "test_type": "REGRESSION"
    },
    "E_AMOUNT_NONE": {
    "message": "Amount is None",
    "severity": "P0",
    "owner": "Client",
    "layer": "schema",
    "test_type": "SMOKE"
    },
    "E_AMOUNT_EMPTY": {
    "message": "Amount is empty or whitespace",
    "severity": "P0",
    "owner": "Client",
    "layer": "schema",
    "test_type": "SMOKE"
    },
    "E_AMOUNT_NOT_NUMBER": {
        "message": "Amount is not a number",
        "severity": "P0",
        "owner": "Client",
        "layer": "parsing",
        "test_type":'REGRESSION'
    },
    "E_AMOUNT_NON_POSITIVE": {
        "message": "Amount is zero or negative",
        "severity": "P0",
        "owner": "Client",
        "layer": "validation",
        "test_type":'REGRESSION'
    },
    "E_CURRENCY_NONE": {
        "message": "Currency is None",
        "severity": "P1",
        "owner": "Client",
        "layer": "schema",
        "test_type":'REGRESSION'
    },
    "E_CURRENCY_NOT_ALLOWED": {
        "message": "Currency is not allowed",
        "severity": "P1",
        "owner": "Client",
        "layer": "validation",
        "test_type":'REGRESSION'
    },
    "E_DEVICE_NONE": {
        "message": "Device is None",
        "severity": "P1",
        "owner": "Client",
        "layer": "schema",
        "test_type":'REGRESSION'
    },
    "E_DEVICE_NOT_ALLOWED": {
        "message": "Device is not allowed",
        "severity": "P1",
        "owner": "Client",
        "layer": "validation",
        "test_type":'REGRESSION'
    },
    "E_STATUS_NONE": {
        "message": "Status is None",
        "severity": "P1",
        "owner": "Client",
        "layer": "schema",
        "test_type":'REGRESSION'
    },
    "E_STATUS_NOT_SUCCESS": {
        "message": "Status is not SUCCESS",
        "severity": "P1",
        "owner": "Client",
        "layer": "business",
        "test_type":'REGRESSION'
    },
}

ALLOWED_CURRENCIES = ['usd', 'cad']
ALLOWED_DEVICE = ['windows', 'ios', 'android']
REQUIRED_KEYS = ['id', 'amount', 'currency', 'status', 'device']

def get_config():
    return{
        'ERRORS': ERRORS,
        'ALLOWED_CURRENCIES': ALLOWED_CURRENCIES,
        'ALLOWED_DEVICE': ALLOWED_DEVICE,
        'REQUIRED_KEYS': REQUIRED_KEYS,
    }

