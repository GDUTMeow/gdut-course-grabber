"""
GDUTCourseGrabber 程序入口。
"""

import argparse
import logging

from gdut_course_grabber import application


def main() -> None:
    logging.basicConfig(level=logging.INFO)
    # httpx 的 INFO 日志会打印完整请求 URL；统一认证请求的查询参数里包含账号、ticket
    # 以及加密后的密码，不能默认写进控制台/日志。
    logging.getLogger("httpx").setLevel(logging.WARNING)

    parser = argparse.ArgumentParser()
    parser.add_argument("--port", "-p", help="port to bind", type=int, required=False, default=0)
    parser.add_argument(
        "--publish",
        "-P",
        help="allow external access",
        action=argparse.BooleanOptionalAction,
        required=False,
        default=False,
    )
    args = parser.parse_args()

    config = application.Config(port=args.port, publish=args.publish)

    application.run(config)


if __name__ == "__main__":
    main()
