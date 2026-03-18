# config.py

FIELDS = {
    "first_name": {"type": "text"},
    "last_name": {"type": "text"},
    "email": {"type": "email"},
    "phone": {"type": "phone"},
    "product_name": {"type": "text"},
    "price": {"type": "number"},
    "discount": {"type": "number"},
    "quantity": {"type": "number"},
    "address": {"type": "text"},
    "city": {"type": "text"},
    "zipcode": {"type": "text"},
    "payment_method": {"type": "text"},
    "delivery_date": {"type": "text"},
    "order_id": {"type": "text"},
    "customer_note": {"type": "text"},
}

APIS = {

    "Create Order": [
        "first_name",
        "email",
        "phone",
        "product_name",
        "price",
        "quantity",
        "address"
    ],

    "Refund Request": [
        "order_id",
        "email",
        "product_name",
        "customer_note"
    ],

    "Product Inquiry": [
        "product_name",
        "email",
        "customer_note"
    ],

    "Discount Claim": [
        "first_name",
        "email",
        "product_name",
        "price",
        "discount"
    ],

    "Delivery Update": [
        "order_id",
        "phone",
        "address",
        "delivery_date"
    ]
}