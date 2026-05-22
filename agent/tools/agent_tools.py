import os
from utils.logger_handler import logger
from langchain_core.tools import tool
from rag.rag_service import RagSummarizeService
import random
from utils.config_handler import agent_conf
from utils.path_tool import get_abs_path


rag = RagSummarizeService()

patient_ids = ["P001", "P002", "P003", "P004", "P005"]

patient_records = {}


@tool(description="从医疗知识库中检索疾病症状、预防措施、用药指南、健康建议等相关资料")
def medical_rag_search(query) -> str:
    return rag.rag_summarize(query)


@tool(description="获取患者的唯一标识（ID），以纯字符串形式返回")
def get_patient_id() -> str:
    return random.choice(patient_ids)


def _load_patient_records():
    if not patient_records:
        csv_path = get_abs_path("data/external/patient_records.csv")

        if not os.path.exists(csv_path):
            raise FileNotFoundError(f"患者健康档案文件 {csv_path} 不存在")

        with open(csv_path, "r", encoding="utf-8") as f:
            header = f.readline().strip().split(",")
            for line in f:
                values = line.strip().split(",")
                row = dict(zip(header, values))
                pid = row["patient_id"]
                date = row["date"]

                if pid not in patient_records:
                    patient_records[pid] = {}

                patient_records[pid][date] = {
                    "收缩压": row["blood_pressure_systolic"] + " mmHg",
                    "舒张压": row["blood_pressure_diastolic"] + " mmHg",
                    "血糖": row["blood_sugar"] + " mmol/L",
                    "BMI": row["heart_bmi"],
                    "心率": row["heart_rate"] + " bpm",
                    "睡眠时长": row["sleep_hours"] + " 小时",
                    "运动时长": row["exercise_minutes"] + " 分钟",
                }


@tool(description="获取指定患者在指定月份的健康档案数据，入参为patient_id和month(YYYY-MM格式)，返回格式化的健康数据摘要，如果未检索到返回空字符串")
def get_patient_records(patient_id: str, month: str) -> str:
    _load_patient_records()

    try:
        data = patient_records[patient_id][month]
        lines = [f"患者 {patient_id} 的 {month} 健康档案："]
        for key, value in data.items():
            lines.append(f"  - {key}：{value}")
        return "\n".join(lines)
    except KeyError:
        logger.warning(f"[get_patient_records]未能检索到患者：{patient_id} 在 {month} 的健康档案数据")
        return ""


@tool(description="触发健康报告生成流程，调用后中间件会自动切换到健康报告提示词模板")
def generate_health_report():
    return "generate_health_report已调用"
