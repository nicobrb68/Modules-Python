
from pydantic import BaseModel, Field, ValidationError, model_validator
from datetime import datetime
from enum import Enum


class Rank(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def validator(self) -> "SpaceMission":

        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")

        valid: bool = False
        for crew in self.crew:
            if crew.rank == Rank.COMMANDER or crew.rank == Rank.CAPTAIN:
                valid = True
        if not valid:
            raise ValueError("Mission must have at least "
                             "one Commander or Captain")

        count = 0
        if self.duration_days > 365:
            for guy in self.crew:
                b = guy.years_experience
                if b >= 5:
                    count += 1
            if count * 2 < len(self.crew):
                raise ValueError("Long missions (> 365 days) need 50% "
                                 "experienced crew (5+ years)")

        for crew in self.crew:
            if not crew.is_active:
                raise ValueError("All crew members must be active")

        return self


def main() -> None:

    print("Space Mission Crew Validation")
    print("======================================")
    print("Valid mission created:")
    crew_data = [
        {"id": "M07", "name": "Sarah Connor", "rank": Rank.COMMANDER,
         "age": 27, "spec": "Mission Command", "exp": 5},
        {"id": "M05", "name": "John Smith", "rank": Rank.LIEUTENANT, "age": 27,
         "spec": "Navigation", "exp": 3},
        {"id": "M06", "name": "Alice Johnson", "rank": Rank.OFFICER, "age": 20,
         "spec": "Engineering", "exp": 9}
    ]

    try:
        crew_members = []
        for data in crew_data:
            member = CrewMember(
                member_id=data["id"],
                name=data["name"],
                rank=data["rank"],
                age=data["age"],
                specialization=data["spec"],
                years_experience=data["exp"]
            )
            crew_members.append(member)
    except ValidationError as e:
        print(e)

    try:
        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="MARS",
            launch_date="2024-02-02T18:38:20",
            duration_days=900,
            crew=crew_members,
            budget_millions=2500.0
        )
        print(f"Mission: {mission.mission_name}")
        print(f"ID: {mission.mission_id}")
        print(f"Destination: {mission.destination}")
        print(f"Duration: {mission.duration_days} days")
        print(f"Budget: ${mission.budget_millions}M")
        print(f"Crew size: {len(mission.crew)}")
        for member in mission.crew:
            print(f"- {member.name} ({member.rank.value}) - "
                  f"{member.specialization}")
    except ValidationError as e:
        print(e.errors()[0]['msg'])

    print("\n======================================")
    print("Expected validation error:")

    try:
        crew_members[0].rank = Rank.CADET
        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="MARS",
            launch_date="2024-02-02T18:38:20",
            duration_days=900,
            crew=crew_members,
            budget_millions=2500.0
        )
    except ValidationError as e:
        print(e.errors()[0]['msg'])


if __name__ == "__main__":
    main()
