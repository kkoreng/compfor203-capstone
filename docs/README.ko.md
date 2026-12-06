# COMPFOR 203 Capstone Project

## 1. 프로젝트 주제

Performance Analysis of Binary Search Trees Based on Insertion Order

데이터 삽입 순서에 따른 이진 탐색 트리(BST)의 성능 분석

## 2. 연구 동기

EECS 280에서 이진 탐색 트리(Binary Search Tree)를 배우면서
데이터의 삽입 순서에 따라 트리의 구조와 성능이 어떻게 달라지는지
궁금해졌다.

동일한 자료구조와 알고리즘을 사용하더라도 트리의 구조에 따라
성능 차이가 발생할 수 있다.

이번 프로젝트에서는 이러한 차이를 실제 컴퓨팅 실험을 통해
확인하고 이론적인 시간 복잡도와 비교하고자 한다.

## 3. 연구 질문

- 데이터의 삽입 순서는 BST의 성능에 어떤 영향을 미치는가?
- 트리의 크기가 증가하면 삽입 및 탐색 시간은 어떻게 변화하는가?
- 실제 측정 결과는 이론적인 시간 복잡도와 일치하는가?

## 4. 사용 기술 및 도구

| 기술 및 도구 | 사용 목적 |
|---|---|
| Python | 자료구조 및 실험 프로그램 구현 |
| BST | 성능 비교 대상 자료구조 |
| Iteration | 반복문 기반 삽입 및 탐색 |
| Recursion | 균형 트리의 삽입 순서 생성 |
| argparse | 실험 조건을 CLI 인자로 설정 |
| random | 무작위 삽입 순서 및 탐색 데이터 생성 |
| time | 실행 시간 측정 |
| csv | 실험 결과 저장 |
| pathlib | 파일 및 디렉터리 관리 |
| pytest | 코드 정확성 검증 |
| Matplotlib | 실험 결과 시각화 예정 |
| Git / GitHub | 버전 관리 및 프로젝트 제출 |
| Mamba | 재현 가능한 실행 환경 구성 |
| SLURM | HPC 작업 제출 및 자원 관리 |
| Great Lakes | 최종 성능 측정 환경 |

## 5. 자료구조 구현

### 5.1. Binary Search Tree

Python을 사용하여 외부 자료구조 라이브러리 없이
이진 탐색 트리를 직접 구현하였다.

bst.py는 Node 클래스와 BinarySearchTree 클래스로 구성된다.

### Node

- value: 노드에 저장된 값
- left: 왼쪽 자식 노드
- right: 오른쪽 자식 노드

### BinarySearchTree

- root: 트리의 루트 노드
- insert(): 데이터 삽입
- search(): 데이터 탐색 및 방문 노드 수 반환

### 5.2. Iterative Algorithm

삽입과 탐색은 재귀 함수 대신 반복문을 사용하여 구현하였다.

Skewed BST에서는 트리의 깊이가 노드의 개수만큼 증가할 수
있으므로 Python의 재귀 깊이 제한을 피하기 위해 반복문을 사용하였다.

## 6. 실험 대상

동일한 BST 구현을 사용하고 데이터의 삽입 순서만 변경하여
세 가지 트리 구조를 생성하였다.

### 6.1. Balanced BST

중앙값을 먼저 삽입하고 왼쪽과 오른쪽 부분의 중앙값을
재귀적으로 선택하여 균형 잡힌 트리를 생성한다.

삽입 순서: 4, 2, 1, 3, 6, 5, 7

          4
        /   \
       2     6
      / \   / \
     1   3 5   7

### 6.2. Random BST

random.shuffle()을 사용하여 데이터의 삽입 순서를
무작위로 변경한다.

삽입 순서 예시: 4, 2, 5, 7, 1, 3, 6

          4
        /   \
       2     5
      / \     \
     1   3     7
              /
             6

### 6.3. Skewed BST

데이터를 오름차순으로 삽입하여 한쪽으로 편향된 트리를 생성한다.

삽입 순서: 1, 2, 3, 4, 5, 6, 7

    1
     \
      2
       \
        3
         \
          4
           \
            5
             \
              6
               \
                7

## 7. 이론적인 시간 복잡도

| 연산 | Balanced | Random (기대값) | Skewed |
|---|---|---|---|
| 단일 삽입 | O(log n) | O(log n) | O(n) |
| 전체 삽입 | O(n log n) | O(n log n) | O(n²) |
| 평균 탐색 | O(log n) | O(log n) | O(n) |
| 공간 복잡도 | O(n) | O(n) | O(n) |

Balanced BST는 균형 잡힌 구조를 가지므로 효율적인 탐색이 가능하다.

Random BST는 무작위 삽입을 통해 평균적으로 효율적인 성능을
기대할 수 있지만 균형이 보장되지는 않는다.

Skewed BST는 연결 리스트와 유사한 구조를 가지므로
최악의 경우 모든 노드를 방문해야 한다.

## 8. 벤치마크 구현

main.py에서 실험 과정을 자동화하였다.

### 주요 함수

| 함수 | 역할 |
|---|---|
| balanced_order() | 균형 트리를 위한 삽입 순서 생성 |
| build_tree() | 주어진 순서에 따라 BST 생성 |
| benchmark() | 삽입 및 탐색 성능 측정 |
| validate() | 알려진 정답을 이용한 계산 정확성 검증 |
| save_results() | 실험 결과를 CSV 파일로 저장 |
| main() | 실험 조건 설정 및 전체 실험 실행 |

### 8.1. 실행 시간 측정

Python의 time.perf_counter()를 사용하여 실행 시간을 측정한다.

```python
start = time.perf_counter()

tree = build_tree(values)

insert_time = time.perf_counter() - start
```

시작 시간과 종료 시간의 차이를 계산하여
전체 삽입 및 탐색에 소요된 시간을 측정한다.

### 8.2. 연산량 측정

실행 시간뿐만 아니라 탐색 과정에서 방문한 노드의 개수도 측정한다.

이를 통해 하드웨어의 성능에 상대적으로 덜 의존하는
알고리즘 자체의 효율성을 비교할 수 있다.

### 8.3. 실행 인자 설정

argparse를 사용하여 소스 코드를 수정하지 않고
실험 조건을 변경할 수 있도록 구현하였다.

- --sizes: 트리의 크기
- --queries: 탐색 횟수
- --trials: 반복 실험 횟수
- --output: 결과 저장 경로

### 8.4. 난수 생성 및 재현성

random.Random(seed)를 사용하여 난수 생성 시드를 고정한다.

각 반복 실험에서 다음 시드를 사용한다.

- Trial 1: 42
- Trial 2: 43
- Trial 3: 44
- Trial 4: 45
- Trial 5: 46

동일한 시드를 사용하면 동일한 난수 생성 과정을 재현할 수 있다.

### 8.5. 공정한 성능 비교

- 동일한 BST 구현 사용
- 동일한 데이터 사용
- 동일한 트리 크기 사용
- 동일한 반복 실험 내에서 동일한 탐색 데이터 사용
- 동일한 실행 환경 사용
- 데이터의 삽입 순서만 변경

## 9. 실험 설계

### Pilot Benchmark

본 실험 이전에 프로그램의 정상 작동 여부를 확인하고,
Great Lakes에서 필요한 컴퓨팅 자원을 추정하기 위한 소규모 실험이다.

| 항목 | 설정 |
|---|---|
| Tree Sizes | 127, 511 |
| Tree Types | Balanced, Random, Skewed |
| Queries | 1,000 |
| Trials | 1 |
| Total Benchmark Runs | 6 |

### Full Benchmark

트리 크기에 따른 성능 변화를 측정하기 위한 본 실험이다.

| 항목 | 설정 |
|---|---|
| Tree Sizes | 255, 1023, 4095, 16383 |
| Tree Types | Balanced, Random, Skewed |
| Queries | 10,000 |
| Trials | 5 |
| Total Benchmark Runs | 60 |
| Total Search Operations | 600,000 |

### 트리 크기 선정 이유

트리 크기를 2^k - 1 형태로 설정하였다.

- 255 = 2^8 - 1
- 1023 = 2^10 - 1
- 4095 = 2^12 - 1
- 16383 = 2^14 - 1

이러한 크기를 사용하면 모든 레벨이 채워진 완전한 균형 구조를
생성할 수 있으며, 데이터 크기에 따른 성능 변화를 비교하기 쉽다.

## 10. 성능 측정 지표

| 항목 | 설명 |
|---|---|
| tree | 트리 종류 |
| size | 전체 노드 수 |
| queries | 탐색 횟수 |
| insert_time | 전체 삽입 시간 |
| search_time | 전체 탐색 시간 |
| average_search_time | 탐색 1회당 평균 실행 시간 |
| average_steps | 탐색 1회당 평균 방문 노드 수 |
| trial | 반복 실험 번호 |
| seed | 난수 생성 시드 |

모든 실행 시간은 초(second) 단위로 측정한다.

실험 결과는 Python의 csv 모듈을 사용하여 저장한다.

## 11. Scientific Validation

main.py의 validate() 함수를 통해
이론적으로 알려진 결과와 실제 계산 결과를 비교한다.

7개의 노드를 가진 BST에서 모든 노드를 한 번씩 탐색할 경우:

### Balanced BST

- Level 1: 1 × 1 = 1
- Level 2: 2 × 2 = 4
- Level 3: 4 × 3 = 12
- Total Steps: 17

### Skewed BST

- Total Steps: 1 + 2 + 3 + 4 + 5 + 6 + 7
- Total Steps: 28

assert를 사용하여 실제 계산 결과가 예상 결과와
일치하는지 검증한다.

## 12. Software Testing

pytest를 사용하여 tests/test_main.py에
자동화된 테스트를 작성하였다.

| 테스트 | 검증 내용 |
|---|---|
| test_insert | 데이터 삽입 정확성 |
| test_search | 데이터 탐색 정확성 |
| test_balanced_order | 균형 트리 삽입 순서 |
| test_balanced_benchmark | 균형 트리의 방문 노드 수 계산 |
| test_skewed_benchmark | 편향 트리의 방문 노드 수 계산 |

테스트 실행 명령어:

```bash
python3 -m pytest -v
```

## 13. Software Environment

environment.yml을 사용하여 재현 가능한 Python 실행 환경을 정의한다.

```yaml
name: compfor203-capstone

channels:
  - conda-forge

dependencies:
  - python=3.12
  - pytest
  - matplotlib
```

Great Lakes에서는 Mamba를 사용하여
해당 환경을 생성하고 프로그램을 실행할 예정이다.

## 14. High-Performance Computing

Great Lakes HPC 클러스터에서 실험을 실행하기 위해
SLURM 배치 스크립트를 작성하였다.

### pilot_job.sh

- 소규모 실험 실행
- CPU: 1 Core
- Memory: 1 GB
- Time Limit: 5 Minutes

### run_job.sh

- 본 실험 실행
- CPU: 1 Core
- Memory: 1 GB
- Time Limit: 10 Minutes

병렬 처리 성능이 아닌 자료구조 자체의 성능 차이를 비교하는
것이 목적이므로 단일 CPU 코어를 사용한다.

실제 자원 사용량은 Great Lakes에서 실험한 후 확인할 예정이다.

## 15. Data Visualization

Matplotlib을 사용하여 CSV 데이터를 시각화할 예정이다.

plot.py에서 다음 그래프를 생성할 계획이다.

- Insertion Time
- Search Time
- Average Search Steps

트리 종류별 성능 차이와 데이터 크기에 따른 성능 변화가
잘 나타나도록 로그 스케일을 사용할 예정이다.

## 16. COMPFOR 203 학습 내용 적용

| 학습 내용 | 프로젝트 적용 |
|---|---|
| Software Development | Python 프로그램 구현 |
| Software Testing | pytest 및 assert 사용 |
| Scientific Validation | 이론값과 계산값 비교 |
| Benchmarking | 실행 시간 및 연산량 측정 |
| Reproducibility | 난수 시드 및 실행 환경 설정 |
| Environment Management | Mamba 및 environment.yml |
| HPC | Great Lakes 실행 환경 준비 |
| Job Scheduling | SLURM 배치 스크립트 작성 |
| Performance Analysis | 자료구조의 시간 복잡도 비교 |
| Data Visualization | Matplotlib 사용 예정 |
| Version Control | Git 및 GitHub 사용 예정 |

## 17. 프로젝트 구조

compfor203-capstone/
├── tests/
│   └── test_main.py
├── results/
│   ├── pilot.csv
│   └── benchmark.csv
├── bst.py
├── main.py
├── pilot_job.sh
├── run_job.sh
├── environment.yml
└── .gitignore

## 18. 프로젝트 진행 상황

### Completed

- [x] 연구 주제 선정
- [x] Binary Search Tree 구현
- [x] Balanced BST 구성
- [x] Random BST 구성
- [x] Skewed BST 구성
- [x] 벤치마크 프로그램 구현
- [x] CLI 실행 인자 설정
- [x] CSV 저장 기능 구현
- [x] 로컬 Pilot Benchmark
- [x] 로컬 Full Benchmark
- [x] Scientific Validation
- [x] pytest 테스트 작성
- [x] pytest 테스트 통과
- [x] environment.yml 작성
- [x] .gitignore 작성
- [x] SLURM 스크립트 작성

### Remaining

- [ ] plot.py 작성
- [ ] GitHub Actions 구성 (선택)
- [ ] README.md 작성
- [ ] GitHub Repository 업로드
- [ ] Great Lakes 실행 환경 구성
- [ ] Great Lakes Pilot Benchmark
- [ ] Great Lakes Full Benchmark
- [ ] SLURM 자원 사용량 분석
- [ ] 최종 실험 결과 시각화
- [ ] 최종 실험 결과 분석
- [ ] 이론적 시간 복잡도와 비교
- [ ] 발표 슬라이드 제작
- [ ] Capstone Project 제출 및 발표