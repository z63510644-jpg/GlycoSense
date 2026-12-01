from assessment_service import assess, validate

def sample():
    return {"age":26,"glucose":91,"bmi":22.4,"systolic":112,
            "family_history":False,"activity":"adequate","smoking":False}

def test_low_demo_scores_zero():
    assert assess(sample())["score"] == 0

def test_score_is_bounded():
    d = sample()
    d.update(age=60, glucose=180, bmi=35, systolic=160, family_history=True, activity="low", smoking=True)
    result = assess(d)
    assert 0 <= result["score"] <= 100

def test_invalid_age():
    d = sample()
    d["age"] = 12
    assert "age" in validate(d)
