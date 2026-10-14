AUTH_TIMER=24
UPLOAD_DIR="media"
ALLOWED_MIME_TYPES={"image/png", "image/jpeg", "image/jpg", "image/gif"}

ADMIN_ALLOWED_PRODUCT_UPTADE_FIELDS={
    "product_status",
    "product_price",
    
}

ADMIN_ALLOWED_MEMBER_UPDATE_FIELDS={
    "member_points",
    "member_status"
}

ALLOWED_PHONE_FORMAT=r"^\+?[0-9]{7,21}"