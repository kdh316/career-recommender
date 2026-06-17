from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class CareerRequest(BaseModel):
    interest: str
    work_type: str
    skill_interest: str


@app.get("/")
def home():
    return {"message": "AI 데이터사이언스 진로 추천 API입니다."}


@app.post("/recommend")
def recommend_career(data: CareerRequest):

    if data.interest == "AI":
        if data.skill_interest == "수학":
            career = "AI 연구원"
            reason = "AI 분야는 수학적 모델링과 알고리즘 이해가 중요하므로 수학 역량을 살릴 수 있는 AI 연구원이 적합합니다."
            skills = "Python, 선형대수, 미적분, 확률통계, 딥러닝"
            roadmap = "Python → 선형대수 → 머신러닝 → 딥러닝 → AI 논문 및 프로젝트"

        elif data.skill_interest == "프로그래밍":
            career = "머신러닝 엔지니어"
            reason = "AI 모델을 직접 구현하고 서비스에 적용하는 개발 중심 진로가 적합합니다."
            skills = "Python, 머신러닝, 딥러닝, FastAPI, Docker"
            roadmap = "Python → 머신러닝 모델 구현 → API 개발 → Docker 배포 → 포트폴리오"

        elif data.skill_interest == "통계":
            career = "데이터 사이언티스트"
            reason = "AI 모델을 데이터 기반으로 해석하고 성능을 개선하는 직무에 적합합니다."
            skills = "Python, 통계, SQL, 머신러닝, 데이터 분석"
            roadmap = "Python → 통계 → SQL → 머신러닝 → 데이터 기반 AI 프로젝트"

        else:
            career = "임베디드 AI 엔지니어"
            reason = "AI 기술을 하드웨어나 전자 시스템과 결합하는 진로가 적합합니다."
            skills = "Python, C/C++, 딥러닝, 임베디드 시스템, 전자공학 기초"
            roadmap = "C/C++ → Python → 임베디드 기초 → 딥러닝 → Edge AI 프로젝트"

    elif data.interest == "데이터분석":
        if data.skill_interest == "수학":
            career = "데이터 사이언티스트"
            reason = "수학적 사고를 바탕으로 데이터를 모델링하고 예측하는 진로가 적합합니다."
            skills = "Python, 선형대수, 확률통계, 머신러닝"
            roadmap = "Python → 수학 기초 → 통계 → 머신러닝 → 예측 모델 프로젝트"

        elif data.skill_interest == "프로그래밍":
            career = "데이터 엔지니어"
            reason = "데이터를 수집, 저장, 처리하는 시스템을 개발하는 진로가 적합합니다."
            skills = "Python, SQL, 데이터베이스, ETL, 클라우드"
            roadmap = "Python → SQL → 데이터베이스 → ETL → 데이터 파이프라인 프로젝트"

        elif data.skill_interest == "통계":
            career = "데이터 분석가"
            reason = "통계적 해석을 통해 데이터에서 의미 있는 인사이트를 찾는 진로가 적합합니다."
            skills = "Python, SQL, 통계, pandas, 데이터 시각화"
            roadmap = "Python → SQL → pandas → 통계 분석 → 시각화 프로젝트"

        else:
            career = "제조 데이터 분석가"
            reason = "전자공학과 데이터 분석을 결합하여 제조·공정 데이터를 분석하는 진로가 적합합니다."
            skills = "Python, 통계, 데이터 분석, 공정 데이터 이해"
            roadmap = "Python → 통계 → 데이터 분석 → 제조 데이터 프로젝트"

    elif data.interest == "웹개발":
        if data.skill_interest == "프로그래밍":
            career = "백엔드 개발자"
            reason = "프로그래밍 역량을 중심으로 서버, API, 데이터베이스를 개발하는 진로가 적합합니다."
            skills = "Python 또는 Java, FastAPI 또는 Spring, 데이터베이스, Git"
            roadmap = "프로그래밍 기초 → 웹 API → 데이터베이스 → Docker 배포 → 웹 프로젝트"

        elif data.skill_interest == "통계":
            career = "서비스 데이터 분석가"
            reason = "웹 서비스에서 발생하는 사용자 데이터를 분석하고 개선 방향을 제안하는 진로가 적합합니다."
            skills = "SQL, Python, 데이터 시각화, 서비스 지표 분석"
            roadmap = "SQL → Python → 웹 로그 분석 → 대시보드 제작"

        elif data.skill_interest == "수학":
            career = "알고리즘 개발자"
            reason = "수학적 사고를 활용해 문제 해결과 알고리즘 설계에 집중하는 진로가 적합합니다."
            skills = "Python 또는 Java, 자료구조, 알고리즘, 문제 해결력"
            roadmap = "프로그래밍 → 자료구조 → 알고리즘 → 코딩테스트 준비"

        else:
            career = "IoT 웹 서비스 개발자"
            reason = "전자공학과 웹개발을 연결하여 기기 데이터를 웹 서비스로 제공하는 진로가 적합합니다."
            skills = "Python, JavaScript, API, IoT 기초"
            roadmap = "프로그래밍 → 웹 API → IoT 기초 → 기기 연동 프로젝트"

    elif data.interest == "클라우드":
        if data.skill_interest == "프로그래밍":
            career = "DevOps 엔지니어"
            reason = "개발과 배포 자동화를 함께 다루는 클라우드 기반 진로가 적합합니다."
            skills = "Linux, Docker, AWS, GitHub Actions, 배포 자동화"
            roadmap = "Linux → Docker → AWS EC2 → CI/CD → 서비스 배포 자동화"

        elif data.skill_interest == "통계":
            career = "클라우드 데이터 엔지니어"
            reason = "클라우드 환경에서 데이터를 저장하고 처리하는 인프라 중심 진로가 적합합니다."
            skills = "SQL, Python, 클라우드 스토리지, 데이터 파이프라인"
            roadmap = "SQL → Python → 클라우드 기초 → 데이터 파이프라인 구축"

        elif data.skill_interest == "수학":
            career = "클라우드 솔루션 아키텍트"
            reason = "논리적 설계 능력을 바탕으로 클라우드 시스템 구조를 설계하는 진로가 적합합니다."
            skills = "네트워크, Linux, AWS, 시스템 설계"
            roadmap = "네트워크 기초 → Linux → AWS → 아키텍처 설계"

        else:
            career = "엣지 컴퓨팅 엔지니어"
            reason = "전자공학 지식과 클라우드 기술을 결합해 엣지 디바이스와 서버를 연결하는 진로가 적합합니다."
            skills = "Linux, 네트워크, 임베디드 기초, 클라우드"
            roadmap = "전자공학 기초 → Linux → 네트워크 → 엣지 컴퓨팅 프로젝트"

    elif data.interest == "반도체":
        if data.skill_interest == "전자공학":
            career = "반도체 연구개발 엔지니어"
            reason = "전자공학 역량을 바탕으로 반도체 공정과 소자 연구에 적합합니다."
            skills = "전자회로, 반도체 공정, 소자 기초, 데이터 분석"
            roadmap = "전자공학 기초 → 반도체 공정 → 소자 이해 → 반도체 프로젝트"

        elif data.skill_interest == "통계":
            career = "반도체 데이터 분석가"
            reason = "반도체 공정 데이터를 분석하여 품질과 수율 개선에 기여할 수 있습니다."
            skills = "Python, 통계, 데이터 분석, 공정 데이터 이해"
            roadmap = "Python → 통계 → 데이터 분석 → 반도체 공정 데이터 프로젝트"

        elif data.skill_interest == "프로그래밍":
            career = "반도체 소프트웨어 엔지니어"
            reason = "반도체 장비나 시스템을 제어하는 소프트웨어 개발 진로가 적합합니다."
            skills = "C/C++, Python, 임베디드 시스템, 장비 제어"
            roadmap = "C/C++ → Python → 임베디드 기초 → 장비 제어 프로젝트"

        else:
            career = "반도체 공정 데이터 연구원"
            reason = "수학적 모델링과 공정 데이터를 활용해 반도체 성능을 분석하는 진로가 적합합니다."
            skills = "수학, 통계, Python, 반도체 공정 이해"
            roadmap = "수학 기초 → 통계 → Python → 반도체 공정 분석"

    else:
        career = "데이터 사이언티스트"
        reason = "관심 분야와 관심 역량을 종합했을 때 데이터 기반 문제 해결 직무가 적합합니다."
        skills = "Python, SQL, 통계, 머신러닝, 프로젝트 경험"
        roadmap = "Python → SQL → 통계 → 머신러닝 → 데이터 프로젝트"

    return {
        "career": career,
        "reason": reason,
        "skills": skills,
        "roadmap": roadmap
    }