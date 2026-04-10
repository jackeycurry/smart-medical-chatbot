from langchain.agents import create_agent
from model.factory import chat_model
from utils.prompt_loader import load_system_prompts
from agent.tools.agent_tools import (rag_summarize, get_weather, get_user_id, get_user_location,
                                     get_current_month, fetch_external_data, fill_context_for_report)
from agent.tools.middleware import monitor_tool, log_before_model, report_prompt_switch
from utils.logger_handler import logger


class ReactAgent:
    def __init__(self):
        if chat_model is None:
            logger.error("Chat model is not initialized. Please check your configuration.")
            raise RuntimeError("Chat model initialization failed")
        
        try:
            system_prompt = load_system_prompts()
            self.agent = create_agent(
                model=chat_model,
                system_prompt=system_prompt,
                tools=[rag_summarize, get_weather, get_user_id, get_user_location,
                       get_current_month, fetch_external_data, fill_context_for_report],
                middleware=[monitor_tool, log_before_model, report_prompt_switch],
            )
            logger.info("ReactAgent initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize ReactAgent: {str(e)}", exc_info=True)
            raise

    def execute_stream(self, query: str):
        try:
            input_dict = {
                "messages": [
                    {"role": "user", "content": query}
                ]
            }

            # 第三个参数context就是上下文runtime中的信息，就是我们做提示词切换的标记
            for chunk in self.agent.stream(input_dict, stream_mode="values", context={"report": False}):
                latest_message = chunk['messages'][-1]
                if latest_message.content:
                    yield latest_message.content.strip() + "\n"
        except Exception as e:
            logger.error(f"Error executing stream: {str(e)}", exc_info=True)
            yield f"抱歉，处理您的请求时出错：{str(e)}"


if __name__ == '__main__':
    try:
        agent = ReactAgent()
        print("ReactAgent initialized successfully")
        print("\n" + "=" * 60)
        print("Agent Response")
        print("=" * 60)
        
        for chunk in agent.execute_stream("给我生成我的使用报告"):
            print(chunk, end="", flush=True)
        
        print("\n" + "=" * 60)
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()