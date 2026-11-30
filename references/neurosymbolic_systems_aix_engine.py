#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
neurosymbolic_systems_aix_engine.py — NDB Systems AIX Deep Twin v2.0.0
=======================================================================
Combines Prof. Jaeyeol Lee's 4-Level Iceberg Framework (Symptom -> Pattern -> Structure -> Mental Model),
Brynjolfsson x Kremer O-Ring Organizational Capital Multiplicative Law + Marginal Bottleneck Derivative Solver,
Tragedy of the Commons OJT Time Reallocation Gate (40/40/20), 0-Dependency SQLite Second-Brain Fact Ontology,
4 Deterministic Immune Rollback Triggers, and 30% Anti-Sycophancy Counter-Argument Generator.
"""
from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

SKILL_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB_PATH = SKILL_ROOT / "data" / "systems_aix_ontology.db"


# ============================================================================
# 0. SQLite Ontology Database (8 Systems AIX Nodes + 5 Core Second Brain Assets)
# ============================================================================

WIKI_SYS_NODES: List[Tuple[str, str, str, str, str]] = [
    (
        "WIKI-SYS-01",
        "Systems Thinking",
        "Iceberg 4-Level Diagnosis Model",
        "symptom_s -> pattern_p -> structure_st -> mental_model_m",
        "WIKI-SYS-05,WIKI-SYS-08",
    ),
    (
        "WIKI-SYS-02",
        "AI Governance",
        "Anti-Sycophancy & Cognitive Offloading Defense",
        "cog_offload_risk, anti_sycophancy_30pct, wiki_source_link",
        "WIKI-SYS-03,WIKI-SYS-06",
    ),
    (
        "WIKI-SYS-03",
        "Second Brain",
        "NDB 5 Core Second Brain Knowledge Assets",
        "spine_pdd, ndb_clinical_v2, samas_hira, scrambler_db, dodo_gait",
        "WIKI-SYS-02,WIKI-SYS-07",
    ),
    (
        "WIKI-SYS-04",
        "Human Capital",
        "OJT Ladder & Tragedy of the Commons Defense",
        "R_OJT >= 0.40, R_Care >= 0.40, R_Recovery <= 0.20",
        "WIKI-SYS-05,WIKI-SYS-07",
    ),
    (
        "WIKI-SYS-05",
        "Org Dynamics",
        "Organizational Capital O-Ring Multiplicative Law",
        "P_NDB = A_AIX * (O1 * O2 * O3 * O4); min(O_i) >= 0.40",
        "WIKI-SYS-01,WIKI-SYS-04",
    ),
    (
        "WIKI-SYS-06",
        "Compliance",
        "Institutional Anchors & Healthcare Regulatory Gates",
        "hira_cut_filter, medical_law_art56, pipa_deidentification",
        "WIKI-SYS-02,WIKI-SYS-03",
    ),
    (
        "WIKI-SYS-07",
        "Strategy",
        "NDB 4th-Path Positioning Strategy",
        "regional_anchor, hyper_aging_fit, high_touch_high_tech",
        "WIKI-SYS-03,WIKI-SYS-08",
    ),
    (
        "WIKI-SYS-08",
        "Leadership",
        "Leadership Paradigm Shift: Gatekeeper to Gardener & Weaver",
        "gardener_environment, weaver_networks, aidet_nurse_care",
        "WIKI-SYS-01,WIKI-SYS-04",
    ),
]

SECOND_BRAIN_ASSETS: List[Tuple[str, str, str, str]] = [
    ("ASSET-01", "척추 PDD 프로토콜", "척추관절센터", "20년 척추 수술·재수술 암묵지 및 경피적 디스크 감압술 표준 프로토콜"),
    ("ASSET-02", "NDB 진료 프로토콜 v2.0", "전 진료과 공통", "남양주백병원 표준 임상 경로(CP) 및 다학제 협진 매뉴얼"),
    ("ASSET-03", "SAMAS 심평원 심사 온톨로지", "원무·심사팀", "심평원 고시·삭감 트리거 사전 방어 및 필수 소견서 기호 규칙"),
    ("ASSET-04", "페인스크램블러 난치성 통증 DB", "도수운동치료·통증센터", "비수술 난치성 신경병증 통증 치료 반응 및 큐잉 데이터베이스"),
    ("ASSET-05", "ndb도도당당걷기 & 스포츠재활", "족부·소아정형·스포츠의학센터", "보행 교정 및 환자 대면 High-Touch 운동 치료 프로토콜"),
]


def init_systems_aix_db(db_path: Path = DEFAULT_DB_PATH) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(str(db_path))
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS wiki_sys_nodes (
            node_id TEXT PRIMARY KEY,
            cluster TEXT NOT NULL,
            title TEXT NOT NULL,
            symbolic_vars TEXT NOT NULL,
            linked_nodes TEXT NOT NULL
        )
        """
    )
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS ndb_second_brain_assets (
            asset_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            owner_department TEXT NOT NULL,
            description TEXT NOT NULL
        )
        """
    )
    cur.executemany("INSERT OR REPLACE INTO wiki_sys_nodes VALUES (?, ?, ?, ?, ?)", WIKI_SYS_NODES)
    cur.executemany("INSERT OR REPLACE INTO ndb_second_brain_assets VALUES (?, ?, ?, ?)", SECOND_BRAIN_ASSETS)
    conn.commit()
    return conn


# ============================================================================
# 1. Core Data Structures & O-Ring / Time Reallocation Symbolic Solvers
# ============================================================================

@dataclass
class IcebergDiagnosis:
    symptom_level1: str
    pattern_level2: str
    structure_level3: str
    mental_model_level4: str
    gardener_weaver_prescription: str


@dataclass
class SystemsAIXAuditResult:
    passed: bool
    oring_performance_score: float
    bottleneck_link: str
    marginal_gain_ranking: Dict[str, float]
    reallocation_passed: bool
    time_allocation: Dict[str, float]
    immune_triggers_tripped: List[str]
    actions: List[str]
    iceberg_diagnosis: IcebergDiagnosis
    anti_sycophancy_30pct_counterarguments: List[str] = field(default_factory=list)
    jev_3sec_briefing: Dict[str, Any] = field(default_factory=dict)


def calculate_oring_organization_capital(
    A_aix: float,
    O1_approval_agility: float,
    O2_inter_center_cooperation: float,
    O3_field_internalization: float,
    O4_regulatory_embedding: float,
) -> Tuple[float, str, bool]:
    """
    Organizational Capital O-Ring Multiplicative Equation (Brynjolfsson x Kremer):
    P_NDB = A_AIX * (O1 * O2 * O3 * O4)
    """
    O_vector = {
        "O1_결재민첩성": O1_approval_agility,
        "O2_센터협진성": O2_inter_center_cooperation,
        "O3_현장체화율": O3_field_internalization,
        "O4_규제내재화": O4_regulatory_embedding,
    }
    product_O = (
        O1_approval_agility
        * O2_inter_center_cooperation
        * O3_field_internalization
        * O4_regulatory_embedding
    )
    P_ndb = round(A_aix * product_O, 4)

    min_key = min(O_vector, key=O_vector.get)
    min_val = O_vector[min_key]
    bottleneck_tripped = min_val < 0.40
    return P_ndb, min_key, bottleneck_tripped


def calculate_oring_marginal_derivatives(
    A_aix: float,
    O1_approval_agility: float,
    O2_inter_center_cooperation: float,
    O3_field_internalization: float,
    O4_regulatory_embedding: float,
) -> Dict[str, float]:
    """
    Computes partial derivatives dP_NDB / dO_i = P_NDB / O_i.
    Proves mathematically why fixing the weakest O-ring yields the highest return over buying new AI tools.
    """
    O_vector = {
        "O1_결재민첩성": max(1e-6, O1_approval_agility),
        "O2_센터협진성": max(1e-6, O2_inter_center_cooperation),
        "O3_현장체화율": max(1e-6, O3_field_internalization),
        "O4_규제내재화": max(1e-6, O4_regulatory_embedding),
    }
    prod_all = 1.0
    for val in O_vector.values():
        prod_all *= val
    p_ndb = A_aix * prod_all
    derivatives = {k: round(p_ndb / v, 4) for k, v in O_vector.items()}
    return dict(sorted(derivatives.items(), key=lambda item: item[1], reverse=True))


def verify_ai_time_reallocation(
    r_ojt: float,
    r_care: float,
    r_recovery: float,
) -> Tuple[bool, List[str]]:
    """
    AI Saved Time Reallocation Inequality (Tragedy of the Commons Defense):
    R_OJT >= 0.40, R_Care >= 0.40, R_Recovery <= 0.20, sum == 1.0
    """
    actions: List[str] = []
    passed = True

    total = r_ojt + r_care + r_recovery
    if abs(total - 1.0) > 1e-2:
        passed = False
        actions.append(f"[재배치 합계 오류] 시간 재배치 비율 합계({total*100:.1f}%)가 100%와 일치하지 않습니다.")
    if r_ojt < 0.40 - 1e-9:
        passed = False
        actions.append(f"[재배치 위반] 주니어 OJT 및 증례 코칭 비율({r_ojt*100:.1f}%) < 40% 기준 미달.")
    if r_care < 0.40 - 1e-9:
        passed = False
        actions.append(f"[재배치 위반] 고밀도 환자 대면 케어 비율({r_care*100:.1f}%) < 40% 기준 미달.")
    if r_recovery > 0.20 + 1e-9:
        passed = False
        actions.append(f"[재배치 위반] 회복 및 프로세스 정비 비율({r_recovery*100:.1f}%) > 20% 기준 초과.")

    return passed, actions


def build_iceberg_4level_diagnosis(
    bottleneck_link: str,
    triggers: Sequence[str],
    symptom_context: str = "AI 도입 후 부서 간 속도 격차 및 주니어 역량 저하 우려",
) -> IcebergDiagnosis:
    """
    Deterministic mapping from tripped triggers & O-Ring bottleneck to Prof. Jaeyeol Lee's 4-Level Iceberg.
    """
    if "[TRIGGER-OJT-COLLAPSE]" in triggers:
        pattern = "단순 차팅·서식 업무를 AI로 대체하면서 신입 직원의 도제식 학습(OJT) 사다리가 동시에 제거되는 패턴"
        structure = "절감된 시간(Delta T_saved)을 OJT에 강제 배분하지 않고 단기 인건비 절감으로만 회수하는 공유지의 비극 구조"
        mental = "'AI가 주니어 인력을 대체할 수 있다'는 근시안적 비용 절감 멘탈 모델"
        rx = "정원사(Gardener) 거버넌스 발동: AI 절감 시간의 40%를 수간호사/선임 프리셉터십 OJT로, 40%를 AIDET 환자 눈맞춤 설명으로 강제 배정"
    elif "[TRIGGER-ORING-ZERO]" in triggers:
        pattern = f"최첨단 AI 솔루션을 도입해도 {bottleneck_link} 병목에서 결재나 협진이 멈춰 전체 성과(P_NDB)가 0에 수렴하는 패턴"
        structure = "센터 간 사일로(Silo) 및 다단계 관료적 결재선이 AI의 처리 속도를 흡수·소멸시키는 O-링 곱셈 구조"
        mental = "'기술(AI 툴)만 사 오면 조직이 저절로 혁신된다'는 기술 결정론 멘탈 모델"
        rx = f"직조자(Weaver) 리더십 발동: 신규 AI 도입을 보류하고 최약체 고리({bottleneck_link})를 0.40 이상으로 끌어올리는 부서 간 협진 핫라인 선행 구축"
    elif "[TRIGGER-COG-OFFLOAD]" in triggers:
        pattern = "원내 임상 자산(PDD/SAMAS/진료프로토콜) 참조 없이 범용 LLM이 그럴듯한 환각·아첨 원고를 양산하는 패턴"
        structure = "기관 세컨드 브레인(NAS/LLM-Wiki)과 생성형 AI 파이프라인이 분리된 인지 외주(Cognitive Offloading) 구조"
        mental = "'범용 AI의 유창한 답변이 곧 전문성이다'라는 무비판적 수용 멘탈 모델"
        rx = "NDB 5대 세컨드 브레인 자산 연결 의무화 및 모든 기획안에 실패 반론 30% 의무 첨부(Anti-Sycophancy Gate)"
    elif "[TRIGGER-REG-ANCHOR]" in triggers:
        pattern = "AI 자동 생성 문구가 심평원 삭감 트리거나 의료법 제56조 과장광고 위반에 반복 노출되는 패턴"
        structure = "출고 전 비식별화(PIPA) 및 SAMAS 급여기준 사전 필터가 결여된 무방비 배포 파이프라인"
        mental = "'속도가 규제 준수보다 우선한다'는 안전 불감증 멘탈 모델"
        rx = "규제의 닻(Institutional Anchor) 내재화: PIPA 비식별화 + 의료법 금칙어 필터 + SAMAS 심사 온톨로지 통과 후 출고"
    else:
        pattern = "기술 역량(A_AIX)과 4대 조직 자본(O1~O4), OJT 사다리(40/40/20)가 균형 있게 공진화하는 선순환 패턴"
        structure = "High-Tech(AI 자동화)가 확보한 시간을 High-Touch(환자 대면 케어 및 주니어 OJT)로 전환하는 제4의 길 구조"
        mental = "문지기(Gatekeeper)에서 정원사(Gardener)·직조자(Weaver)로 진화한 NDB 시스템 리더십 멘탈 모델"
        rx = f"현재 최우선 관리 고리({bottleneck_link})의 한계 이득이 가장 높으므로 NDB Together 미팅에서 센터 간 협진 피드백 루프를 지속 강화"

    return IcebergDiagnosis(
        symptom_level1=symptom_context,
        pattern_level2=pattern,
        structure_level3=structure,
        mental_model_level4=mental,
        gardener_weaver_prescription=rx,
    )


def generate_anti_sycophancy_30pct_counterarguments(
    bottleneck_link: str,
    r_ojt: float,
    r_care: float,
) -> List[str]:
    """
    [[WIKI-SYS-02]] Mandatory 30% Anti-Sycophancy Counter-Argument Generator.
    Surfaces 3 concrete field-failure risks and pre-emptive defenses even when a plan looks good.
    """
    return [
        (
            f"[반론 1 - 측정 착시 리스크] AI로 절감된 시간(OJT {r_ojt*100:.0f}%, 대면케어 {r_care*100:.0f}%)이 "
            "실제 현장에서는 보이지 않는 신규 행정 잡무(Shadow Work)로 증발할 위험이 있습니다. "
            "→ 방어책: 주간 단위 '제거된 기존 업무 목록(Stop-Doing List)'을 먼저 확정하십시오."
        ),
        (
            f"[반론 2 - {bottleneck_link} 반발 리스크] 병목 고리({bottleneck_link}) 개편 과정에서 중간관리자(수간호사/팀장)가 "
            "권한 축소나 감사 부담으로 인식하여 형식적 수치만 입력할 가능성이 있습니다. "
            "→ 방어책: 통제형 평가가 아닌 OJT 코칭 마일리지 및 다학제 협진 인센티브로 유인합치(IC)를 설계하십시오."
        ),
        (
            "[반론 3 - 세컨드 브레인 노후화 리스크] 원내 LLM-Wiki(PDD·SAMAS·진료프로토콜)가 분기별로 갱신되지 않으면 "
            "과거 급여기준이 고정관념으로 작용해 새로운 삭감을 부를 수 있습니다. "
            "→ 방어책: 매월 심평원 이의신청 결과를 SAMAS 온톨로지에 역주입하는 폐루프를 의무화하십시오."
        ),
    ]


# ============================================================================
# 2. Main INSA 3-Layer Neuro-Symbolic Audit Engine
# ============================================================================

def audit_ndb_systems_aix(
    A_aix: float,
    O1: float,
    O2: float,
    O3: float,
    O4: float,
    r_ojt: float,
    r_care: float,
    r_recovery: float,
    uses_external_llm_without_wiki: bool,
    cuts_junior_hiring_or_skips_ojt: bool,
    has_phi_or_medical_ad_violation: bool,
    symptom_context: str = "남양주백병원 AI 전환(AX) 및 부서 운영 거버넌스 감사",
) -> SystemsAIXAuditResult:
    """
    INSA 3-Layer Full Decision & Immune Audit Engine.
    """
    init_systems_aix_db()
    triggers: List[str] = []
    actions: List[str] = []

    # 1. O-Ring Multiplicative Score & Marginal Derivatives
    P_ndb, min_link, oring_bottleneck = calculate_oring_organization_capital(A_aix, O1, O2, O3, O4)
    marginal_ranking = calculate_oring_marginal_derivatives(A_aix, O1, O2, O3, O4)
    if oring_bottleneck:
        triggers.append("[TRIGGER-ORING-ZERO]")
        actions.append(
            f"[면역 롤백] 조직 자본 병목 {min_link} < 0.40 감지! 고가 AI 툴 도입을 중단하고 조직 관행 개편(한계이득 1순위: {min_link})을 선행하십시오."
        )

    # 2. Time Reallocation Audit
    realloc_passed, realloc_actions = verify_ai_time_reallocation(r_ojt, r_care, r_recovery)
    actions.extend(realloc_actions)

    if cuts_junior_hiring_or_skips_ojt or r_ojt < 0.40 - 1e-9:
        triggers.append("[TRIGGER-OJT-COLLAPSE]")
        actions.append(
            "[면역 롤백] AI 핑계 신입 채용 중단 또는 OJT 사다리 붕괴 감지! 인력 감축안을 기각하고 40%(OJT)/40%(대면케어)/20%(회복) 재배치안을 강제합니다."
        )

    # 3. Cognitive Offloading Audit
    if uses_external_llm_without_wiki:
        triggers.append("[TRIGGER-COG-OFFLOAD]")
        actions.append(
            "[면역 롤백] 원내 검증자료(NAS/Wiki) 없는 범용 LLM 단순위임 감지! 출고를 차단하고 NDB 5대 세컨드 브레인 연결 및 반론 30%를 강제합니다."
        )

    # 4. Regulatory Anchor Audit
    if has_phi_or_medical_ad_violation:
        triggers.append("[TRIGGER-REG-ANCHOR]")
        actions.append(
            "[면역 롤백] 심평원 삭감 트리거, 의료법 제56조 위반 또는 PHI 외부 유출 위험 감지! 즉시 배포를 중단하고 비식별화 및 SAMAS 사전 감사를 거치십시오."
        )

    overall_passed = len(triggers) == 0 and realloc_passed
    if overall_passed:
        actions.append("NDB Systems AIX 4대 면역 게이트 및 O-링 조직 자본 검증 완전 통과.")

    iceberg = build_iceberg_4level_diagnosis(min_link, triggers, symptom_context=symptom_context)
    counter_args = generate_anti_sycophancy_30pct_counterarguments(min_link, r_ojt, r_care)

    ndb_score = round(min(100.0, max(35.0, (P_ndb * 65.0) + (35.0 if overall_passed else 0.0))), 1)
    jev_briefing = {
        "M1_AI_Recommended_Action": iceberg.gardener_weaver_prescription,
        "M0_AI_Rejected_Noise": (
            "범용 LLM 무검증 외주, AI 핑계 주니어 OJT 축소, 병목 고리 방치 상태의 고가 AI 도입, 비식별화/SAMAS 필터 없는 외부 출고 전면 차단"
            if not overall_passed
            else f"단순 기술 도입 만능주의 기각 및 최약체 고리({min_link}) 방치 차단"
        ),
        "NDB_Confidence_Score": ndb_score,
    }

    return SystemsAIXAuditResult(
        passed=overall_passed,
        oring_performance_score=P_ndb,
        bottleneck_link=min_link,
        marginal_gain_ranking=marginal_ranking,
        reallocation_passed=realloc_passed,
        time_allocation={"OJT": r_ojt, "Care": r_care, "Recovery": r_recovery},
        immune_triggers_tripped=triggers,
        actions=actions,
        iceberg_diagnosis=iceberg,
        anti_sycophancy_30pct_counterarguments=counter_args,
        jev_3sec_briefing=jev_briefing,
    )


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="NDB Systems AIX Deep Twin v2.0 Neuro-Symbolic Audit CLI")
    parser.add_argument("--mode", choices=["pass_demo", "trap_demo"], default="pass_demo")
    parser.add_argument("--json", action="store_true", help="Output full JSON report")
    args = parser.parse_args(argv)

    if args.mode == "trap_demo":
        res = audit_ndb_systems_aix(
            A_aix=1.5, O1=0.80, O2=0.35, O3=0.75, O4=0.90,
            r_ojt=0.30, r_care=0.50, r_recovery=0.20,
            uses_external_llm_without_wiki=True,
            cuts_junior_hiring_or_skips_ojt=True,
            has_phi_or_medical_ad_violation=False,
        )
    else:
        res = audit_ndb_systems_aix(
            A_aix=1.8, O1=0.85, O2=0.80, O3=0.82, O4=0.92,
            r_ojt=0.45, r_care=0.40, r_recovery=0.15,
            uses_external_llm_without_wiki=False,
            cuts_junior_hiring_or_skips_ojt=False,
            has_phi_or_medical_ad_violation=False,
        )

    if args.json:
        print(json.dumps(asdict(res), ensure_ascii=False, indent=2))
    else:
        b = res.jev_3sec_briefing
        print("=== [NDB Systems AIX Deep Twin v2.0 — JEV 3-Second Briefing] ===")
        print(f"1) AI 추천 행동 (M=1): {b['M1_AI_Recommended_Action']}")
        print(f"2) AI 버린 행동 (M=0): {b['M0_AI_Rejected_Noise']}")
        print(f"3) 결정 신뢰도 점수  : {b['NDB_Confidence_Score']} / 100")
        print(f"Audit Passed: {res.passed} | O-Ring Score: {res.oring_performance_score} | Bottleneck: {res.bottleneck_link}")
        print(f"Triggers Tripped: {res.immune_triggers_tripped}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
