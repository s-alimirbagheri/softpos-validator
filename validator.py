
def normalize_keys_safe(tx):
    clean_tx = {}
    for raw_key, value in tx.items():
        normilized_key = str(raw_key).lower().strip()
        if normilized_key in clean_tx:
            return None, "E_DUPLICATE_KEY"
        clean_tx[normilized_key] = value
    return clean_tx, None

def empty_keys(tx, config = None):
    if "" in tx:
        return "E_EMPTY_KEY"
    return None

def error_on_keys(tx, config):
    required = config['REQUIRED_KEYS']

    ex = set(tx) - set(required)
    mi = set(required) - set(tx)

    if mi: return "E_MISSING_KEYS"
    if ex: return "E_EXTRA_KEYS"
    return None

#------------------------------------------------------------------------------------>business validation
def control_id(tx, config = None):
    cId = tx.get('id')
    if cId is None:
        return "E_ID_NONE"
    cId = str(tx.get('id')).strip()
    if cId == "":
        return "E_ID_EMPTY"


    try:
        k = int(cId)
        if k < 0:
             return "E_INVALID_ID"
        return None
    except(ValueError,TypeError):
        return "E_ID_NOT_NUMBER"

def parse_amount(tx, config = None):
    amount = tx.get('amount')
    if amount is None:
        return "E_AMOUNT_NONE"
    amount = str(tx.get('amount')).strip()
    if amount == "":
        return "E_AMOUNT_EMPTY"

    try:
        am = float(amount)
        if am <= 0:
            return "E_AMOUNT_NON_POSITIVE"
        return None
    except(ValueError,TypeError):
        return "E_AMOUNT_NOT_NUMBER"
    
    
def invalid_currency(tx, config):
    allowed_currency = config['ALLOWED_CURRENCIES']
    cur = tx.get('currency')
    if cur is None:
        return "E_CURRENCY_NONE"
    try:
        c = str(tx.get('currency'))
        if c.lower().strip() not in allowed_currency:
            return "E_CURRENCY_NOT_ALLOWED"
        return None
    except(ValueError,TypeError):
        return "E_CURRENCY_NOT_ALLOWED"
    
def invalid_device(tx, config):
    allowed_device = config['ALLOWED_DEVICE']
    dev = tx.get('device')
    if dev is None:
        return "E_DEVICE_NONE"
    try:
        d = str(tx.get('device'))
        if d.lower().strip() not in allowed_device:
            return "E_DEVICE_NOT_ALLOWED"
        return None
    except(ValueError,TypeError):
        return "E_DEVICE_NOT_ALLOWED"
    
def invalid_status(tx, config = None):
    st = tx.get('status')
    if st is None:
        return "E_STATUS_NONE"
    try:
        i = str(tx.get('status'))
        if i.lower().strip() != 'success':
            return "E_STATUS_NOT_SUCCESS"
        return None
    except(ValueError,TypeError):
        return "E_STATUS_NOT_SUCCESS"
    
#----------------------------------------------------------------validation
def schema_validation(tx,config):
    normalized, collision_error = normalize_keys_safe(tx)
    if collision_error:
        return None, collision_error
    
    validators = [empty_keys, error_on_keys]

    for f in validators:
        reason = f(normalized, config)
        if reason:
            return None, reason
    return normalized, None
    
def business_validation(normalized, config):
    validators = [control_id, parse_amount, invalid_currency, invalid_device, invalid_status]

    for f in validators:
        reason = f(normalized, config)
        if reason:
            return None, reason
    return normalized, None

def validate(tx, config):
    normalized, collision_error = schema_validation(tx, config)
    if collision_error :
        return collision_error
    else:
        return business_validation(normalized, config)

    

