from functools import wraps
from traceback import format_exception
from fastapi import HTTPException
from os import environ
from telegram import Bot
from telegram.request import HTTPXRequest
from uuid import uuid4
from httpx import ProxyError, TimeoutException, RequestError
import re
from source.lib.extractor_exception import ExtractorError

TOKEN = environ.get("BOT_TOKEN", None)
if not TOKEN:
    raise Exception("BOT_TOKEN is not set in environment variables")
CHAT_ID = "-1002311426306"  # Replace with your group chat ID
TOPIC_ID = 57264  # Replace with your topic ID


bot: Bot = None


def get_bot():
    global bot
    if not bot:
        req = HTTPXRequest(write_timeout=8, read_timeout=8, pool_timeout=3, connect_timeout=8, proxy=None, httpx_kwargs={
            'trust_env': False
        })
        bot = Bot(TOKEN, request=req)
    return bot


def show_errors(func):
    @wraps(func)
    async def wrapper(*args, **kwargs):
        try:
            return await func(*args, **kwargs)
        except HTTPException as e:
            raise e
        except TimeoutException as e:
            message = "\n".join(format_exception(e))
            try:
                await get_bot().send_document(
                    document=message.encode("utf-8"),
                    chat_id=CHAT_ID,
                    filename=f"error_{uuid4()}.txt",
                    caption="⚠️ - Timeout Error\nmessage: {}, inputs ```{}```".format(
                        e.__str__(), format(kwargs)
                    ),
                    message_thread_id=TOPIC_ID,
                )
            except: pass
            raise HTTPException(
                500,
                {
                    "type": "Timeout Error",
                    "message": "This error already sent to developer and maintenance team, try again with a different payload",
                    "error": message,
                },
            )
        except ProxyError as e:
            message = "\n".join(format_exception(e))
            try:
                await get_bot().send_document(
                    document=message.encode("utf-8"),
                    chat_id=CHAT_ID,
                    filename=f"error_{uuid4()}.txt",
                    caption="🛑 - Proxy Error\nmessage: {}, inputs ```{}```".format(
                        e.__str__(), format(kwargs)
                    ),
                    message_thread_id=TOPIC_ID,
                )
            except: pass
            print(message)
            raise HTTPException(
                500,
                {
                    "type": "Proxy Error",
                    "message": "This error already sent to developer and maintenance team",
                    "error": message,
                },
            )
        except RequestError as e:
            message = "\n".join(format_exception(e))
            try:
                await get_bot().send_document(
                    document=message.encode("utf-8"),
                    chat_id=CHAT_ID,
                    filename=f"error_{uuid4()}.txt",
                    caption="🛑 - Request Error\nmessage: {}, inputs ```{}```".format(
                        e.__str__(), format(kwargs)
                    ),
                    message_thread_id=TOPIC_ID,
                )
            except: pass
            raise HTTPException(
                500,
                {
                    "type": "Request Error",
                    "message": "This error already sent to developer and maintenance team",
                    "error": message,
                },
            )
        except ExtractorError as e:
            message = "\n".join(format_exception(e))
            try:
                await get_bot().send_document(
                    document=message.encode("utf-8"),
                    chat_id=CHAT_ID,
                    filename=f"error_{uuid4()}.txt",
                    caption="🛑 - Extractor Error\nmessage: {}, inputs ```{}```".format(
                        e.__str__(), format(kwargs)
                    ),
                    message_thread_id=TOPIC_ID,
                )
            except: pass
            raise HTTPException(
                500,
                {
                    "type": "Extractor Error",
                    "message": "This error already sent to developer and maintenance team",
                    "error": message,
                },
            )
        except BaseException as e:
            traces = format_exception(e)
            message = "\n".join(traces)
            err_type = "Undefined"
            mm = re.search(
                r"\/lib\/(extract_region_response|extractor_place)\.py\"\,\sline\s\d+",
                message,
                re.MULTILINE | re.DOTALL,
            )
            print(mm)
            if mm:
                err_type = "Extractor"
            print(err_type)
            print(message)
            # try:
                # await get_bot().send_document(
                #     document=message.encode("utf-8"),
                #     chat_id=CHAT_ID,
                #     filename=f"error_{uuid4()}.txt",
                #     caption="🛑 - {} Error\nmessage: {}, inputs {}".format(
                #         err_type, e.__str__(), format(kwargs)
                #     ),
                #     message_thread_id=TOPIC_ID,
                # )
            # except: pass
            raise HTTPException(
                500,
                {
                    "type": "{} Error".format(err_type),
                    "message": "try with different payload",
                    "error": message,
                },
            )

    return wrapper
