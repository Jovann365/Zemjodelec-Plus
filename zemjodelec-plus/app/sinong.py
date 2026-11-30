def build_ask_body(conversation, question, think=False):
    farm = conversation.farm
    history = conversation.history

    body = {
        'longitude': farm.longitude,
        'latitude': farm.latitude,
        'question': question,
        'language': conversation.language,
        'think': think,
        'history': conversation.history,
    }

    if history is None:
        if conversation.include_farm_data:
            farm_data = farm.farm_payload()
            if farm_data:
                body["farm"] = farm_data

        if conversation.include_soil_overrides:
            soil_data = farm.soil_payload()
            if soil_data:
                body["soil_override"] = soil_data

    return body

