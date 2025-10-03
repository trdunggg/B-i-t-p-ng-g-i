class Player:
    """
    Đại diện cho một cầu thủ bóng đá với các thuộc tính kỹ năng khác nhau.
    """
    def __init__(self, name: str, endurance: int, sprint: int, dribble: int, passing: int, shooting: int):
       
        self.__name = name
        self.__endurance = endurance
        self.__sprint = sprint
        self.__dribble = dribble
        self.__passing = passing
        self.__shooting = shooting

    
    def get_name(self) -> str:
        return self.__name

    def get_endurance(self) -> int:
        return self.__endurance

    def get_sprint(self) -> int:
        return self.__sprint

    def get_dribble(self) -> int:
        return self.__dribble

    def get_passing(self) -> int:
        return self.__passing

    def get_shooting(self) -> int:
        return self.__shooting

   
    def set_name(self, name: str):
        self.__name = name

    def set_endurance(self, endurance: int):
        self.__endurance = endurance

    def set_sprint(self, sprint: int):
        self.__sprint = sprint

    def set_dribble(self, dribble: int):
        self.__dribble = dribble

    def set_passing(self, passing: int):
        self.__passing = passing

    def set_shooting(self, shooting: int):
        self.__shooting = shooting

    
    def __str__(self) -> str:
        
        return (f"Player: {self.__name}\n"
                f"Endurance: {self.__endurance}\n"
                f"Sprint: {self.__sprint}\n"
                f"Dribble: {self.__dribble}\n"
                f"Passing: {self.__passing}\n"
                f"Shooting: {self.__shooting}\n") 


class Team:
    """
    Đại diện cho một đội bóng đá, bao gồm một danh sách các đối tượng Player.
    """
    def __init__(self, name: str, rating: int, players: list):
       
        self.__name = name
        self.__rating = rating
        self.__players = players 

  
    def get_name(self) -> str:
        return self.__name
    
    def get_rating(self) -> int:
        return self.__rating

    def get_players(self) -> list:
        return self.__players

   
    def set_name(self, name: str):
        self.__name = name
        
    def set_rating(self, rating: int):
        self.__rating = rating
        
    def set_players(self, players: list):
        self.__players = players




ronaldo = Player("Ronaldo", 95, 99, 88, 75, 97)
messi = Player("Messi", 90, 92, 98, 96, 95)
print("--- Thông tin Cầu thủ (Player) ---")
print(ronaldo)
print(messi)


print(f"Tên ban đầu của Ronaldo: {ronaldo.get_name()}")
ronaldo.set_name("Cristiano Ronaldo")
print(f"Tên sau khi cập nhật: {ronaldo.get_name()}")
print(f"Kỹ năng Dribble của Messi: {messi.get_dribble()}")

players_list = [ronaldo, messi]
dream_team = Team("Dream Team", 99, players_list)

print("\n--- Thông tin Đội bóng (Team) ---")
print(f"Tên Đội: {dream_team.get_name()}")
print(f"Đánh giá Đội: {dream_team.get_rating()}")
print(f"Số lượng Cầu thủ trong Đội: {len(dream_team.get_players())}")
print(f"Cầu thủ đầu tiên trong Đội: {dream_team.get_players()[0].get_name()}")