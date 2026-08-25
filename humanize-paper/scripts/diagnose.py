#!/usr/bin/env python3
"""
humanize-paper 诊断脚本:只定位候选位置,不下判决。

用法:
    python3 diagnose.py paper.tex            # 单文件
    python3 diagnose.py sections/*.tex       # 多文件合并

它统计全文分布层信号,输出候选清单供人工判断。它 **不** 修改文本,
**不** 给"AI 概率",指标高只意味着"值得看一眼",不意味着一定要改(见 SKILL.md C8)。

依赖:仅标准库。LaTeX 会做粗清洗(去命令/公式/注释),不追求完美。
"""
import re
import sys
import glob
from collections import Counter

# ---- LaTeX 粗清洗 ----------------------------------------------------------
def strip_latex(text):
    text = re.sub(r"(?<!\\)%.*", "", text)                 # 行注释
    text = re.sub(r"\\begin\{(equation|align|figure|table|tabular|algorithm)\*?\}.*?"
                  r"\\end\{\1\*?\}", " ", text, flags=re.S)  # 环境整块
    text = re.sub(r"\$\$.*?\$\$", " ", text, flags=re.S)
    text = re.sub(r"\$[^$]*\$", " ", text)                 # 行内公式
    text = re.sub(r"\\(cite|ref|label|eqref|citep|citet)\{[^}]*\}", " ", text)
    text = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^}]*\})?", " ", text)  # 其它命令
    text = re.sub(r"[{}]", " ", text)
    return re.sub(r"[ \t]+", " ", text)

def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z(])", text.strip())
    return [s.strip() for s in parts if len(s.split()) >= 3]

def paragraphs(text):
    return [p.strip() for p in re.split(r"\n\s*\n", text) if len(p.split()) >= 8]

# ---- 指标 ------------------------------------------------------------------
DISCOURSE = ["However", "Moreover", "Furthermore", "Consequently", "Therefore",
             "Additionally", "Nevertheless", "Nonetheless", "Thus", "Hence",
             "In addition", "In particular", "Notably", "Specifically"]
PARA_OPENERS = ["To ", "In this", "In order", "Furthermore", "Moreover",
                "Additionally", "We ", "Our ", "This "]
FILLER = ["it is worth noting", "it is important to note", "plays a crucial role",
          "plays a pivotal role", "a wide range of", "delve", "pivotal",
          "landscape", "realm", "seamless", "comprehensive", "underscore",
          "showcase", "tapestry", "rich set of", "not only", "in recent years"]
HEDGE = ["may ", "might ", "could ", "seem", "appear", "potentially", "arguably",
         "we do not claim", "not merely", "rather than simply"]

def std(xs):
    if len(xs) < 2:
        return 0.0
    m = sum(xs) / len(xs)
    return (sum((x - m) ** 2 for x in xs) / (len(xs) - 1)) ** 0.5

def report(name, raw):
    text = strip_latex(raw)
    sents = sentences(text)
    paras = paragraphs(text)
    words = text.lower().split()
    nw = max(len(words), 1)

    print(f"\n{'='*70}\n{name}\n{'='*70}")
    if len(sents) < 4:
        print("  (文本过短,跳过分布统计)")
        return

    lens = [len(s.split()) for s in sents]
    m = sum(lens) / len(lens)
    cv = std(lens) / m if m else 0
    print(f"句子数 {len(sents)} | 均长 {m:.1f} 词 | 标准差 {std(lens):.1f} | "
          f"变异系数 CV={cv:.2f}")
    print("  * 只与同类章节或目标 venue 参考语料比较；不使用通用 CV 阈值")

    if paras:
        plens = [len(p.split()) for p in paras]
        pcv = std(plens) / (sum(plens)/len(plens))
        print(f"段落数 {len(paras)} | 段长变异系数 CV={pcv:.2f}")

    dm = sum(1 for s in sents if any(s.startswith(d) or f" {d.lower()} " in s.lower()
                                     for d in DISCOURSE))
    print(f"显式连接词句 {dm}/{len(sents)} ({100*dm/len(sents):.0f}%)")

    openers = Counter()
    for p in paras:
        first = p.split(".")[0]
        for o in PARA_OPENERS:
            if first.startswith(o):
                openers[o.strip()] += 1
                break
    dup = {k: v for k, v in openers.items() if v >= 2}
    if dup:
        note = ""
        # 实验论文 Results 里 "We + 动作" 引出实验是社区惯例,高 FP,不要机械改
        if set(dup) <= {"We", "Our"}:
            note = "  (注:Results 里 We+动作引出实验是社区惯例,高 FP;只在连续同构时才看)"
        print(f"重复段首模式: {dup}  <-- 检查是否连续承担相同功能{note}")

    hits = {f: text.lower().count(f) for f in FILLER if text.lower().count(f)}
    if hits:
        print(f"高频填充/评价词(每千词 {1000*sum(hits.values())/nw:.1f} 次): "
              f"{dict(sorted(hits.items(), key=lambda x:-x[1]))}")

    hh = sum(text.lower().count(h) for h in HEDGE)
    print(f"hedge 标记密度: 每千词 {1000*hh/nw:.1f} 次")

    # 只报告重复标点/元标签形状，不推断文本来自哪个模型
    emd = len(re.findall(r"—|(?<=\w) -- (?=\w)|(?<=\w)---(?=\w)", raw))
    if emd:
        print(f"破折号(em-dash): {emd} 处,每段 {emd/max(len(paras),1):.1f}；"
              "只在跨段重复同一修辞功能时复核")
    # 只匹配元标签，不匹配理论论文里正常的「条件/对象: 数学」引导
    # (如 "On ELF:" "At termination:" "For a regular partition:" 是高 FP,已排除)
    META = ("problem", "key insight", "insight", "fix", "upshot", "takeaway",
            "reason", "catch", "caveat", "punchline", "bottom line", "gist",
            "the thing", "tldr", "why this matters", "why it matters",
            "the point", "the goal", "the idea", "the answer", "the result is")
    cand = re.findall(r"(?m)^\s*[*_]{0,2}([A-Z][A-Za-z'’ ]{1,28}):\s+\w", raw)
    labels = [l for l in cand if len(l.split()) <= 4
              and any(m in l.lower() for m in META)]
    if len(labels) >= 2:
        print(f"冒号小标签式行文: {len(labels)} 处 {labels[:5]}  <-- 检查是否应写进完整句子")
    print("  提示:以上只是候选定位。是否修改看 SKILL.md 优先级——数字/引用/claim 不动。")

def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(1)
    files = []
    for a in args:
        files.extend(glob.glob(a))
    if not files:
        print("没有匹配的文件")
        sys.exit(1)
    for f in files:
        try:
            report(f, open(f, encoding="utf-8").read())
        except Exception as e:
            print(f"跳过 {f}: {e}")

if __name__ == "__main__":
    main()
