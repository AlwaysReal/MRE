class Movie:
    def __init__(self, id: str, title: str, runtime: int, rating: int, genre_id: str):
        self._id = id
        self._title = title
        self._runtime = runtime
        self._rating = rating
        self._genre_id = genre_id

    def getTitle(self) -> str:
        return self._title
    
    def getId(self) -> str:
        return self._id
    
    def getRuntime(self) -> int:
        return self._runtime
    
    def getRating(self) -> int:
        return self._rating
    
    def getGenre(self) -> int:
        return self._genre_id
    
class Genre:
    def __init__(self, id: str, category: str):
        self._id = id
        self._category = category

    def getId(self) -> str:
        return self._id
    
    def getCategory(self) -> str:
        return self._category

