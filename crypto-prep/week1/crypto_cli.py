import argparse
import base64

def main():
    parser = argparse.ArgumentParser(description="简易 Hex / Base64 命令行编解码工具")
    parser.add_argument("text", help="要编码或解码的字符串")
    parser.add_argument(
        "--mode",
        choices=["hex-enc", "hex-dec", "b64-enc", "b64-dec"],
        required=True,
        help="选择操作模式",
    )
    args = parser.parse_args()

    try:
        if args.mode == "hex-enc":
            print(args.text.encode("utf-8").hex())
        elif args.mode == "hex-dec":
            print(bytes.fromhex(args.text).decode("utf-8"))
        elif args.mode == "b64-enc":
            print(base64.b64encode(args.text.encode("utf-8")).decode("ascii"))
        elif args.mode == "b64-dec":
            print(base64.b64decode(args.text).decode("utf-8"))
    except ValueError:
        print("输入错误：请检查你的 Hex 或 Base64 字符串格式是否合法！")
    except UnicodeDecodeError:
        print("解码错误：还原出来的字节不是合法的 UTF-8 文本！")

if __name__ == "__main__":
    main()