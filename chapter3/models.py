"""

1. from sqlalchemy import Column, ForeignKey, Integer, String, Float, Date
데이터베이스 테이블을 파이썬 객체로 표현해야 하므로 
이 파일에서는 먼저 SQLAlchemy에서 제공하는 각종 데이터 유형을 가져온다. 
각 필드의 데이터 타입은 여기서 가져온 유형을 활용해 정의한다. 
SQLAlchemy에서 지원하는 데이터 유형에 대해 더 알고 싶다면 SQLAlchemy 데이터 유형 계층 구조를 참조한다. 


2. from sqlalchemy.orm import relationship
이 함수는 테이블 간의 외래 키 관계를 설정할 때 사용한다. 

3. from database import Base
database.py에서 정의한 Base 클래스를 가져온다. 
이 Base는 models.py 파일에 정의할 모든 테이블 클래스의 기반이 되는 표준 템플릿이다.


"""

from sqlalchemy import Column, ForeignKey, Integer, String, Float, Date
from sqlalchemy.orm import relationship

from database import Base


class Player(Base):
    __tablename__ = "player"
    # SQLAlchemy는 내부적으로 __tablename__ 을 명시하면, 클래스를 실제 테이블과 자동으로 연결해준다.

    player_id = Column(Integer, primary_key=True, index=True)
    gsis_id = Column(String, nullable=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    position = Column(String, nullable=False)
    last_changed_date = Column(Date, nullable=False)

    performances = relationship("Performance", back_populates="player")

    teams = relationship("Team", secondary="team_player", back_populates="players")

class Performance(Base):
    __tablename__ = "performance"

    performance_id = Column(Integer, primary_key=True, index=True)
    week_number = Column(String, nullable=True)
    fantasy_points = Column(Float, nullable=False)
    last_changed_date = Column(Date, nullable=False)

    player_id = Column(Integer, ForeignKey("player.player_id"))

    player = relationship("Player", back_populates="performances")

class League(Base):
    __tablename__ = "league"

    league_id = Column(Integer, primary_key=True, index=True)
    league_name = Column(String, nullable=True)
    scoring_type = Column(String, nullable=True)
    last_changed_date = Column(Date, nullable=True)

    teams = relationship("Team", back_populates="league")

class Team(Base):
    __tablename__ = "team"

    team_id = Column(Integer, primary_key=True, index=True)
    team_name = Column(String, nullable=True)
    last_changed_date = Column(Date, nullable=False)

    league_id = Column(Integer, ForeignKey("league.league_id"))

    league = relationship("League", back_populates="teams")

    players = relationship("Player", secondary="team_player", back_populates="teams")

class TeamPlayer(Base):
    __tablename__ = "team_player"

    team_id = Column(Integer, ForeignKey("team.team_id"), primary_key=True, index=True)
    player_id = Column(Integer, ForeignKey("player.player_id"), primary_key=True, index=True)
    last_changed_date = Column(Date, nullable=False)