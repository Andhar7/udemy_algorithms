# Node is value and pointer

header = {
    "value": 21,
    "pointer_1": {
        "value": 22,
        "pointer_2": {
            "value": 23,
            "pointer_3": {
                "value": 24,
                "pointer_4": None
            }
        }
    }
}

print(header["pointer_1"]["pointer_2"]["pointer_3"]["value"])