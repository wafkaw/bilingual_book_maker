#!/usr/bin/env python3
"""
查看和编辑翻译进度文件 (.temp.bin)
"""
import pickle
import sys
from pathlib import Path


def inspect_progress_file(bin_file_path):
    """检查进度文件内容"""
    try:
        with open(bin_file_path, "rb") as f:
            p_to_save = pickle.load(f)

        print(f"📊 进度文件分析: {bin_file_path}")
        print(f"{'='*60}")
        print(f"总段落数: {len(p_to_save)}")
        print(f"{'='*60}\n")

        # 显示前5个和后5个段落
        print("📝 前5个段落:")
        for i, text in enumerate(p_to_save[:5], 1):
            preview = text[:80].replace('\n', '\\n')
            print(f"  [{i}] {preview}...")

        if len(p_to_save) > 10:
            print(f"\n  ... (中间省略 {len(p_to_save) - 10} 个段落) ...\n")

        print(f"📝 后5个段落:")
        start_idx = max(6, len(p_to_save) - 4)
        for i, text in enumerate(p_to_save[-5:], start_idx):
            preview = text[:80].replace('\n', '\\n')
            print(f"  [{i}] {preview}...")

        return p_to_save

    except FileNotFoundError:
        print(f"❌ 文件不存在: {bin_file_path}")
        return None
    except Exception as e:
        print(f"❌ 读取失败: {e}")
        return None


def view_paragraph(p_to_save, index):
    """查看指定段落"""
    if 0 <= index < len(p_to_save):
        print(f"\n段落 #{index}:")
        print("-" * 60)
        print(p_to_save[index])
        print("-" * 60)
    else:
        print(f"❌ 索引超出范围 (0-{len(p_to_save)-1})")


def remove_last_n_paragraphs(bin_file_path, n):
    """删除最后 N 个段落（用于重新翻译）"""
    try:
        with open(bin_file_path, "rb") as f:
            p_to_save = pickle.load(f)

        original_count = len(p_to_save)

        if n >= original_count:
            print(f"⚠️  警告: 要删除的数量({n})大于等于总数量({original_count})")
            confirm = input("是否删除所有段落? (yes/no): ")
            if confirm.lower() != 'yes':
                print("❌ 取消操作")
                return False
            p_to_save = []
        else:
            p_to_save = p_to_save[:-n]

        # 备份原文件
        backup_path = f"{bin_file_path}.backup"
        with open(bin_file_path, "rb") as src:
            with open(backup_path, "wb") as dst:
                dst.write(src.read())
        print(f"✅ 已备份到: {backup_path}")

        # 保存修改后的文件
        with open(bin_file_path, "wb") as f:
            pickle.dump(p_to_save, f)

        print(f"✅ 成功删除最后 {n} 个段落")
        print(f"   原数量: {original_count}")
        print(f"   新数量: {len(p_to_save)}")
        return True

    except Exception as e:
        print(f"❌ 操作失败: {e}")
        return False


def remove_from_index(bin_file_path, start_index):
    """从指定索引开始删除所有段落"""
    try:
        with open(bin_file_path, "rb") as f:
            p_to_save = pickle.load(f)

        original_count = len(p_to_save)

        if start_index < 0 or start_index >= original_count:
            print(f"❌ 索引超出范围 (0-{original_count-1})")
            return False

        removed_count = original_count - start_index
        p_to_save = p_to_save[:start_index]

        # 备份
        backup_path = f"{bin_file_path}.backup"
        with open(bin_file_path, "rb") as src:
            with open(backup_path, "wb") as dst:
                dst.write(src.read())
        print(f"✅ 已备份到: {backup_path}")

        # 保存
        with open(bin_file_path, "wb") as f:
            pickle.dump(p_to_save, f)

        print(f"✅ 成功删除从索引 {start_index} 开始的 {removed_count} 个段落")
        print(f"   原数量: {original_count}")
        print(f"   新数量: {len(p_to_save)}")
        return True

    except Exception as e:
        print(f"❌ 操作失败: {e}")
        return False


def main():
    import argparse

    parser = argparse.ArgumentParser(
        description="查看和编辑翻译进度文件",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用示例:
  # 查看进度文件
  python inspect_progress.py .book.temp.bin

  # 查看指定段落
  python inspect_progress.py .book.temp.bin --view 100

  # 删除最后50个段落（用于重新翻译）
  python inspect_progress.py .book.temp.bin --remove-last 50

  # 从索引200开始删除所有段落
  python inspect_progress.py .book.temp.bin --remove-from 200
        """
    )

    parser.add_argument("file", help="进度文件路径 (例如: .book.temp.bin)")
    parser.add_argument("--view", type=int, metavar="INDEX",
                       help="查看指定索引的段落")
    parser.add_argument("--remove-last", type=int, metavar="N",
                       help="删除最后 N 个段落")
    parser.add_argument("--remove-from", type=int, metavar="INDEX",
                       help="从指定索引开始删除所有段落")

    args = parser.parse_args()

    # 检查文件是否存在
    if not Path(args.file).exists():
        print(f"❌ 文件不存在: {args.file}")
        sys.exit(1)

    # 加载并显示基本信息
    p_to_save = inspect_progress_file(args.file)
    if p_to_save is None:
        sys.exit(1)

    # 执行操作
    if args.view is not None:
        view_paragraph(p_to_save, args.view)

    elif args.remove_last is not None:
        remove_last_n_paragraphs(args.file, args.remove_last)

    elif args.remove_from is not None:
        remove_from_index(args.file, args.remove_from)


if __name__ == "__main__":
    main()
