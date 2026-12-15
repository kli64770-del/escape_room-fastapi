from pydantic import BaseModel,Field
from typing import Literal

TABLES = ["""CREATE TABLE IF NOT EXISTS rooms(
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(50) NOT NULL,
difficulty VARCHAR(25) NOT NULL,
duration_minutes BOOL NOT NULL,
max_players INT NOT NULL,
is_active BOOL NOT NULL);
""",
"""CREATE TABLE IF NOT EXISTS teams(
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(50) NOT NULL,
players_count INT NOT NULL);
""",
"""CREATE TABLE IF NOT EXISTS puzzles(
id INT AUTO_INCREMENT PRIMARY KEY,
room_id INT NOT NULL,
question VARCHAR(50) NOT NULL,
answer VARCHAR(50)NOT NULL,
puzzle_type VARCHAR(25) NOT NULL,
hint VARCHAR(50) NOT NULL);
""",
"""CREATE TABLE IF NOT EXISTS booking(
id INT AUTO_INCREMENT PRIMARY KEY,
room_id INT NOT NULL,
team_id INT NOT NULL,
start_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
status bool NOT NULL);
""",
"""CREATE TABLE IF NOT EXISTS games(
id INT AUTO_INCREMENT PRIMARY KEY,
booking_id INT NOT NULL,
status  BOOL NOT NULL,
time_used INT NOT NULL,
hints_used INT NOT NULL,
mistakes INT NOT NULL,
solved_count INT NOT NULL,
score INT NOT NULL);
""",
"""CREATE TABLE IF NOT EXISTS game_puzzles(
id INT AUTO_INCREMENT PRIMARY KEY,
game_id INT NOT NULL,
puzzle_id INT NOT NULL,
is_solved INT NOT NULL,
hint_solved INT NOT NULL);
"""
]

class Rooms(BaseModel):
    name : str = Field(gt =0)
    difficulty : str 
    duration_minutes : int = Field(ge = 1)
    max_players :int = Field(ge = 3)
    is_active : bool

class Teams(BaseModel):
    name : str  = Field(min_length=1)
    players_count : int = Field(ge = 1)



