"""Prototype affordability logic for RentFairly."""

from dataclasses import dataclass


@dataclass
class RentalOption:
    name: str
    rent: float
    utilities: float
    parking: float = 0.0
    fees_monthly_estimate: float = 0.0
    monthly_income: float = 0.0

    @property
    def total_monthly_cost(self) -> float:
        return self.rent + self.utilities + self.parking + self.fees_monthly_estimate

    @property
    def rent_to_income_percent(self) -> float:
        if self.monthly_income <= 0:
            return 0.0
        return (self.total_monthly_cost / self.monthly_income) * 100


def affordability_category(percent: float) -> str:
    if percent == 0:
        return "income not provided"
    if percent <= 30:
        return "affordable"
    if percent <= 40:
        return "stretched"
    return "high risk"


if __name__ == "__main__":
    sample = RentalOption(
        name="Sample Apartment",
        rent=1800,
        utilities=220,
        parking=75,
        fees_monthly_estimate=50,
        monthly_income=6500,
    )
    print(sample.name)
    print("Total monthly cost:", sample.total_monthly_cost)
    print("Rent-to-income %:", round(sample.rent_to_income_percent, 2))
    print("Category:", affordability_category(sample.rent_to_income_percent))
