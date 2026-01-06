from datetime import datetime 
class  Rating:

    def __init__(self, par_reviewer:str, par_comment:str, par_rating_date:datetime = datetime.now(), par_score:int = 3):
        self.reviewer = par_reviewer
        self.comment = par_comment
        self.rating_date = par_rating_date
        self.score = par_score
        

    # ********** property reviewer - (setter/getter) ***********
    @property
    def reviewer(self) -> str:
        """ The reviewer property. """
        return self.__reviewer
    
    @reviewer.setter
    def reviewer(self, value: str) -> None:
        self.__reviewer = value
    
    
    # ********** property comment - (setter/getter) ***********
    @property
    def comment(self) -> str:
        """ The comment property. """
        return self.__comment
    
    @comment.setter
    def comment(self, value: str) -> None:
        self.__comment = value
    
    
    # ********** property rating_date - (setter/getter) ***********
    @property
    def rating_date(self) -> datetime:
        """ The rating_date property. """
        return self.__rating_date
    
    @rating_date.setter
    def rating_date(self, value: datetime) -> None:
        self.__rating_date = value
    


    # ********** property score - (setter/getter) ***********
    @property
    def score(self) -> int:
        """ The score property. """
        return self.__score
    
    @score.setter
    def score(self, value: int) -> None:
        if isinstance(value, int) and value >=1 and value <=5:
            self.__score = value
        else:
            raise ValueError("Error: Invalid score")
    
    
    def __eq__(self, other)->bool:
        if self.reviewer == other.reviewer and self.comment == other.comment:
            return True
        else:
            return False
        
    def __str__(self):
        return f'{self.score} by {self.reviewer} [{self.rating_date}]'
    
    def __repr__(self):
        return f"{self.score} {self.reviewer}"
    
    def get_detail_info(self):
        return f"Rating by {self.reviewer.upper()}:\n\t- Comment: {self.comment} \n\t- Score: {self.score}\n\t- Date: {self.rating_date}"