import itertools  # 효율적인 조합(순열) 생성을 위한 표준 라이브러리
import zipfile    # ZIP 파일 압축 해제 및 암호 대조를 위한 라이브러리
import time       # 시작/종료 시간 측정 및 로그 출력을 위한 라이브러리
import os         # 파일 존재 여부 확인 등 시스템 조작을 위한 라이브러리

def unlock_zip(zip_file_path, output_pass_file):
    """
    ZIP 파일의 암호를 무차별 대입(Brute Force) 방식으로 해독하는 함수
    """
    start_time = time.ctime()  # 해독 시작 시각 기록 (출력용)
    print(f"해독 시작 시간: {start_time}")
    
    # 암호에 사용될 문자셋 정의 (숫자 0-9와 소문자 a-z)
    characters = "0123456789abcdefghijklmnopqrstuvwxyz"
    
    # itertools.product를 사용하여 36^6(약 21억 개)의 모든 6자리 조합 생성 (제너레이터 방식)
    attempts = itertools.product(characters, repeat=6)
    count = 0  # 시도 횟수를 카운트하기 위한 변수

    # 생성된 모든 조합을 하나씩 꺼내어 대조 시작
    for combo in attempts:
        password = "".join(combo)  # 튜플 형태의 조합을 하나의 문자열로 결합 (예: ('a','b'...) -> "ab...")
        count += 1
        
        try:
            # zipfile 객체를 생성하여 해당 암호로 압축 해제 시도
            with zipfile.ZipFile(zip_file_path) as zf:
                # pwd 인자는 바이트 형태를 요구하므로 utf-8로 인코딩하여 전달
                zf.extractall(pwd=password.encode('utf-8'))
                
                # 압축 해제에 성공하면 아래 코드가 실행됨
                print(f"\n" + "="*30)
                print(f"★ 암호 발견: {password} ★")
                print(f"총 시도 횟수: {count:,}번")
                print(f"="*30)
                
                # 발견된 암호를 지정된 텍스트 파일(password.txt)에 저장
                with open(output_pass_file, 'w') as f:
                    f.write(password)
                
                return  # 암호를 찾았으므로 함수를 즉시 종료
                
        except (zipfile.BadZipFile, RuntimeError, Exception):
            # 암호가 틀리거나(RuntimeError) 파일에 문제가 있을 경우 예외 처리 후 다음 조합으로 진행
            pass
        
        # 사용자 경험(UX)을 위해 100,000번 시도할 때마다 터미널에 진행 로그 출력
        if count % 100000 == 0:
            print(f"현재 {count:,}번째 조합 시도 중...")

# --- 프로그램 실행부 ---
if __name__ == "__main__":
    # 과제 명세서에 따른 파일 경로 설정
    zip_path = "emergency_storage_key.zip"
    result_path = "password.txt"
    
    # 파일이 존재하는지 확인 후 해독 함수 호출 (예외 처리 제약사항 준수)
    if os.path.exists(zip_path):
        unlock_zip(zip_path, result_path)
    else:
        print(f"에러: {zip_path} 파일을 찾을 수 없습니다. 경로를 확인하세요.")