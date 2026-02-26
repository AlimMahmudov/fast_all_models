from pydantic import BaseModel


class HousePredictSchema(BaseModel):
    GrLivArea: int
    YearBuilt: int
    GarageCars: int
    TotalBsmtSF: int
    FullBath: int
    OverallQual: int
    Neighborhood: str


class BankPredictSchema(BaseModel):
    person_age: float
    person_income: float
    person_emp_exp: int
    person_home_ownership: str
    loan_amnt: float
    loan_int_rate: float
    credit_score: int


class DiabetesPersonSchema(BaseModel):
    Pregnancies: int
    Glucose: int
    BloodPressure: int
    SkinThickness: int
    Insulin: int
    BMI: float
    DiabetesPedigreeFunction: float
    Age: int


class TelecomSchema(BaseModel):
    gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float
    TotalCharges: float


class StudentSchema(BaseModel):
    gender: str
    race_ethnicity : str
    parental_education: str
    lunch: str
    test_preparation: str
    math_score: int
    reading_score: int


class AvocadoSchema(BaseModel):
    firmness: int
    hue: int
    saturation: int
    brightness: int
    color_category: str
    sound_db: int
    weight_g: int
    size_cm3: int



class TitanicSchema(BaseModel):
    Embarked: str
    Fare: float
    Parch: int
    SibSp: int
    Age: float
    Sex: str
    Pclass: int


class MushroomsSchema(BaseModel):
    cap_shape: str
    cap_surface: str
    cap_color: str
    bruises: str
    odor: str
    gill_attachment: str
    gill_spacing: str
    gill_size: str
    gill_color: str
    stalk_shape: str
    stalk_root: str
    stalk_surface_above_ring: str
    stalk_surface_below_ring: str
    stalk_color_above_ring: str
    stalk_color_below_ring: str
    veil_color: str
    ring_number: str
    ring_type: str
    spore_print_color: str
    population: str
    habitat: str