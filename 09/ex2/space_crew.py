from pydantic import BaseModel, Field, \
    ValidationError, model_validator
from datetime import datetime
from enum import Enum


class Rank(Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank = Field()
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime = Field()
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def mission_validation(self) -> 'SpaceMission':
        if not self.mission_id.startswith("M"):
            raise ValueError(
                "Mission ID must start with \"M\""
            )
        rank_check = any(
            m.rank in (Rank.COMMANDER, Rank.CAPTAIN) for m in self.crew
        )
        if not rank_check:
            raise ValueError(
                "Must have at least one Commander or Captain"
            )
        if self.duration_days > 365:
            exp = sum(1 for m in self.crew if m.years_experience >= 5)
            if exp / len(self.crew) < 0.5:
                raise ValueError(
                    "Long missions (> 365 days) need 50% "
                    "experienced crew (5+ years)"
                )
        if not all(m.is_active for m in self.crew):
            raise ValueError(
                "All crew members must be active"
            )
        return self


def main() -> None:
    print("Space Mission Crew Validation")
    print("=========================================")
    try:
        valid_mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date="2024-05-01T08:00:00",
            duration_days=900,
            budget_millions=2500.0,
            crew=[
                CrewMember(
                    member_id="C01",
                    name="Sarah Connor",
                    rank="commander",
                    age=45,
                    specialization="Mission Command",
                    years_experience=15),
                CrewMember(
                    member_id="C02",
                    name="John Smith",
                    rank="lieutenant",
                    age=34,
                    specialization="Navigation",
                    years_experience=8),
                CrewMember(
                    member_id="C03",
                    name="Alice Johnson",
                    rank="officer",
                    age=29,
                    specialization="Engineering",
                    years_experience=6)
            ]
        )
        print("Valid mission created:")
        print(f"Mission: {valid_mission.mission_name}")
        print(f"ID: {valid_mission.mission_id}")
        print(f"Destination: {valid_mission.destination}")
        print(f"Duration: {valid_mission.duration_days} days")
        print(f"Budget: ${valid_mission.budget_millions}M")
        print(f"Crew size: {len(valid_mission.crew)}")
        print("Crew members:")
        for member in valid_mission.crew:
            print(
                f"- {member.name} ({member.rank.value})"
                f" - {member.specialization}")
        print("\n=========================================")
        invalid_mission = SpaceMission(
            mission_id="M2024_MOON",
            mission_name="Moon Base Repair",
            destination="Moon",
            launch_date="2026-03-10T08:00:00",
            duration_days=30,
            budget_millions=500.0,
            crew=[
                CrewMember(
                    member_id="C04",
                    name="Bob",
                    rank="officer",
                    age=30,
                    specialization="Engineering",
                    years_experience=5)
            ]
        )
        print("Valid mission created:")
        print(f"Mission: {invalid_mission.mission_name}")
        print(f"ID: {invalid_mission.mission_id}")
        print(f"Destination: {invalid_mission.destination}")
        print(f"Duration: {invalid_mission.duration_days} days")
        print(f"Budget: ${invalid_mission.budget_millions}M")
        print(f"Crew size: {len(invalid_mission.crew)}")
        print("Crew members:")
        for member in invalid_mission.crew:
            print(
                f"- {member.name} ({member.rank.value})"
                f" - {member.specialization}")
    except ValidationError as e:
        print("Expected validation error:")
        for error in e.errors():
            print(error['msg'])


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("ERROR:", e)
