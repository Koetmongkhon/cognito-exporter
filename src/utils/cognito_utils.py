def extract_user_response(user):
    username = user.get("Username", "")
    attrs = user.get("Attributes", [])
    createdAt = user.get("UserCreateDate")
    updatedAt = user.get("UserLastModifiedDate")
    enable = user.get("Enabled")
    status = user.get("UserStatus")
    mfaOptions = user.get("MFAOptions")

    parsedAttrs = extract_attributes(attrs)
    email = parsedAttrs.pop("email", "")

    return {
        "username": username,
        "email": email,
        "attrs": parsedAttrs,
        "createdAt": createdAt,
        "updatedAt": updatedAt,
        "enable": enable,
        "status": status,
        "mfaOptions": mfaOptions,
    }


def extract_attributes(attrs):
    """Convert Cognito attribute list -> dict"""
    return {a["Name"]: a["Value"] for a in attrs}
