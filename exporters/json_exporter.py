import json
from pathlib import Path

from models.resume import Resume


def export_resume_json(resume: Resume, output_path: str | Path) -> Path:
    """
    Export resume to JSON format.
    
    Args:
        resume: Resume object to export
        output_path: Path where JSON file will be saved
        
    Returns:
        Path to the generated JSON file
    """
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Serialize resume to JSON
    resume_data = resume.model_dump(mode='json')
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(resume_data, f, indent=2, ensure_ascii=False)
    
    return output_path
