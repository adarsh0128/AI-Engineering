from app.schemas.job_application import JobApplicationCreate, JobApplicationUpdate

data=JobApplicationCreate(
    company_name="Test Company",
    job_title="Test Job Title",
    job_description="Test Job Description",
    job_url="https://www.example.com/job",
    status="saved",
    notes="Test notes"
)

print(data)