
def get_template(name):
    if name == "food":
        return """
                {location}에서 음식점을 검색 해줘
              """
    if name == "hotel":
        return """
                {location}에서 호텔을 검색 해줘
              """