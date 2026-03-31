import json
import os

def generate_readme():
    file_path = 'study_plan.json'
    if not os.path.exists(file_path):
        print(f"❌ '{file_path}' 파일이 없습니다.")
        return

    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    prob_map = data.get('problem_data', {})

    def get_info(num):
        info = prob_map.get(str(num))
        # 기본값 설정
        res = {"title": "제목 정보 없음", "link": "#", "algo": "-", "reason": "-"}
        
        if isinstance(info, str):
            res["title"] = info
            res["link"] = f"https://www.acmicpc.net/problem/{num}"
        elif isinstance(info, dict):
            res["title"] = info.get("title", "제목 정보 없음")
            res["algo"] = info.get("algo", "-")
            res["reason"] = info.get("reason", "-")
            
            p_type = info.get("type", "baekjoon").lower()
            if p_type == "swea":
                swea_id = info.get("id")
                res["link"] = f"https://swexpertacademy.com/main/code/problem/problemDetail.do?contestProbId={swea_id}"
            else:
                res["link"] = f"https://www.acmicpc.net/problem/{num}"
        return res

    content = "# 🐢 SW 역량테스트 A형 대비 스터디\n\n"
    content += "매주 정해진 문제를 풀고 Commit 올려주세요!\n\n"
    content += "## 📅 주차별 스터디 일정\n"

    for week in data.get('weeks', []):
        is_current = (week['title'] == data['current_week'])
        status_tag = " ⭐ (이번 주)" if is_current else ""
        
        content += f"### {week['title']}{status_tag}\n"
        # 표 헤더 (알고리즘과 추천 이유 포함)
        content += "| 문제 번호 | 문제 이름 | 주요 알고리즘 | 추천 이유 | 링크 |\n"
        content += "| :---: | :--- | :--- | :--- | :---: |\n"
        
        for num in week['problems']:
            p = get_info(num)
            content += f"| {num} | {p['title']} | {p['algo']} | {p['reason']} | [바로가기]({p['link']}) |\n"
        content += "\n"

    content += "---\n\n"

    if 'extra_topics' in data:
        content += "## 📚 별도 문제\n"
        for item in data['extra_topics']:
            content += f"<details>\n<summary><b>{item['topic']} (펼치기)</b></summary>\n\n"
            content += "| 문제 번호 | 문제 이름 | 링크 |\n| :---: | :--- | :---: |\n"
            for num in item['problems']:
                p = get_info(num)
                content += f"| {num} | {p['title']} | [바로가기]({p['link']}) |\n"
            content += "\n</details>\n\n"

    with open('README.md', 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("✅ README.md 업데이트 완료! (SWEA 상세 정보 포함)")

if __name__ == "__main__":
    generate_readme()