# binary_tree_solver.py
class TreeNode:
    """二叉树节点类"""

    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

    def __repr__(self):
        return f"Node({self.val})"


class InputProcessor:
    @staticmethod
    def parse_sequence(input_str):
        """解析输入序列，支持空格/逗号分隔"""
        separators = [' ', ',', '，', ';']
        for sep in separators:
            if sep in input_str:
                return [x.strip() for x in input_str.split(sep) if x.strip()]
        return list(input_str)

    @staticmethod
    def validate_sequences(seq1, seq2, seq_type):
        """验证序列合法性"""
        if len(seq1) != len(seq2):
            raise ValueError("序列长度不一致")
        if sorted(seq1) != sorted(seq2):
            raise ValueError("序列元素不一致")
        if len(set(seq1)) != len(seq1):
            raise ValueError("序列中存在重复元素")


class TreeBuilder:
    def __init__(self):
        self.steps = []
        self.step_count = 0

    def build_from_pre_in(self, preorder, inorder, depth=0):
        """已知先序+中序构建二叉树"""
        if not preorder or not inorder:
            return None

        self.step_count += 1
        root_val = preorder[0]
        root = TreeNode(root_val)
        root_index = inorder.index(root_val)

        current_step = {
            'step': self.step_count,
            'depth': depth,
            'preorder': preorder.copy(),
            'inorder': inorder.copy(),
            'action': f"选择根节点: {root_val}",
            'root': root_val,
            'left_inorder': inorder[:root_index],
            'right_inorder': inorder[root_index + 1:],
            'left_preorder': preorder[1:1 + root_index],
            'right_preorder': preorder[1 + root_index:],
            'explanation': f"中序划分: {inorder[:root_index]} | {root_val} | {inorder[root_index + 1:]}\n先序划分: {root_val} | {preorder[1:1 + root_index]} | {preorder[1 + root_index:]}"
        }

        self.steps.append(current_step)
        root.left = self.build_from_pre_in(preorder[1:1 + root_index], inorder[:root_index], depth + 1)
        root.right = self.build_from_pre_in(preorder[1 + root_index:], inorder[root_index + 1:], depth + 1)
        return root

    def build_from_post_in(self, postorder, inorder, depth=0):
        """已知后序+中序构建二叉树"""
        if not postorder or not inorder:
            return None

        self.step_count += 1
        root_val = postorder[-1]
        root = TreeNode(root_val)
        root_index = inorder.index(root_val)

        current_step = {
            'step': self.step_count,
            'depth': depth,
            'postorder': postorder.copy(),
            'inorder': inorder.copy(),
            'action': f"选择根节点: {root_val}",
            'root': root_val,
            'left_inorder': inorder[:root_index],
            'right_inorder': inorder[root_index + 1:],
            'left_postorder': postorder[:root_index],
            'right_postorder': postorder[root_index:-1],
            'explanation': f"中序划分: {inorder[:root_index]} | {root_val} | {inorder[root_index + 1:]}\n后序划分: {postorder[:root_index]} | {postorder[root_index:-1]} | {root_val}"
        }

        self.steps.append(current_step)
        root.left = self.build_from_post_in(postorder[:root_index], inorder[:root_index], depth + 1)
        root.right = self.build_from_post_in(postorder[root_index:-1], inorder[root_index + 1:], depth + 1)
        return root


class TraversalGenerator:
    @staticmethod
    def preorder_traversal(root):
        if not root:
            return []
        return [root.val] + TraversalGenerator.preorder_traversal(root.left) + TraversalGenerator.preorder_traversal(
            root.right)

    @staticmethod
    def inorder_traversal(root):
        if not root:
            return []
        return TraversalGenerator.inorder_traversal(root.left) + [root.val] + TraversalGenerator.inorder_traversal(
            root.right)

    @staticmethod
    def postorder_traversal(root):
        if not root:
            return []
        return TraversalGenerator.postorder_traversal(root.left) + TraversalGenerator.postorder_traversal(
            root.right) + [root.val]


class StepVisualizer:
    @staticmethod
    def display_steps(steps, mode):
        print("\n" + "=" * 60)
        print(f"📝 {mode} 解题步骤详解")
        print("=" * 60)
        for step in steps:
            indent = "  " * step['depth']
            print(f"\n{indent}步骤{step['step']}: {step['action']}")
            print(f"{indent}  {step['explanation']}")
            if step['depth'] == 0:
                print(f"{indent}  ──────────────────────────")

    @staticmethod
    def display_tree_structure(root, prefix="", is_left=True):
        if root is None:
            return
        print(prefix + ("├── " if is_left else "└── ") + str(root.val))
        new_prefix = prefix + ("│   " if is_left else "    ")
        if root.left:
            StepVisualizer.display_tree_structure(root.left, new_prefix, True)
        if root.right:
            StepVisualizer.display_tree_structure(root.right, new_prefix, False)


class UserInterface:
    def __init__(self):
        self.processor = InputProcessor()
        self.visualizer = StepVisualizer()

    def run(self):
        print("🌳 二叉树遍历序列转换解题器")
        print("=" * 50)

        while True:
            try:
                mode = self.select_mode()
                if mode == 'exit':
                    break
                sequences = self.input_sequences(mode)
                result, steps, tree = self.solve_problem(mode, sequences)
                self.display_results(mode, sequences, result, steps, tree)
            except Exception as e:
                print(f"❌ 错误: {e}")
            if not self.ask_continue():
                break

    def select_mode(self):
        print("\n请选择解题模式:")
        print("1. 已知先序+中序 → 求后序")
        print("2. 已知后序+中序 → 求先序")
        print("3. 退出程序")
        choice = input("请输入选择 (1/2/3): ").strip()
        return {
            '1': 'pre_in_to_post',
            '2': 'post_in_to_pre',
            '3': 'exit'
        }.get(choice, 'pre_in_to_post')

    def input_sequences(self, mode):
        if mode == 'pre_in_to_post':
            preorder = self.processor.parse_sequence(input("请输入先序序列: "))
            inorder = self.processor.parse_sequence(input("请输入中序序列: "))
            self.processor.validate_sequences(preorder, inorder, "pre_in")
            return {'preorder': preorder, 'inorder': inorder}
        else:
            postorder = self.processor.parse_sequence(input("请输入后序序列: "))
            inorder = self.processor.parse_sequence(input("请输入中序序列: "))
            self.processor.validate_sequences(postorder, inorder, "post_in")
            return {'postorder': postorder, 'inorder': inorder}

    def solve_problem(self, mode, sequences):
        builder = TreeBuilder()
        if mode == 'pre_in_to_post':
            tree = builder.build_from_pre_in(sequences['preorder'], sequences['inorder'])
            result = TraversalGenerator.postorder_traversal(tree)
        else:
            tree = builder.build_from_post_in(sequences['postorder'], sequences['inorder'])
            result = TraversalGenerator.preorder_traversal(tree)
        return result, builder.steps, tree

    def display_results(self, mode, sequences, result, steps, tree):
        print("\n" + "🎯 解题结果 ".ljust(60, '='))
        if mode == 'pre_in_to_post':
            print(f"先序序列: {' '.join(sequences['preorder'])}")
            print(f"中序序列: {' '.join(sequences['inorder'])}")
            print(f"后序序列: {' '.join(result)}")
        else:
            print(f"后序序列: {' '.join(sequences['postorder'])}")
            print(f"中序序列: {' '.join(sequences['inorder'])}")
            print(f"先序序列: {' '.join(result)}")

        show_steps = input("\n是否显示详细解题步骤? (y/n): ").lower() == 'y'
        if show_steps:
            mode_name = "先序+中序→后序" if mode == 'pre_in_to_post' else "后序+中序→先序"
            self.visualizer.display_steps(steps, mode_name)

        show_tree = input("\n是否显示二叉树结构? (y/n): ").lower() == 'y'
        if show_tree:
            print("\n🌲 二叉树结构:")
            self.visualizer.display_tree_structure(tree)

    def ask_continue(self):
        return input("\n是否继续解题? (y/n): ").lower() == 'y'


def main():
    try:
        ui = UserInterface()
        ui.run()
        print("\n👋 感谢使用二叉树遍历解题器！")
    except KeyboardInterrupt:
        print("\n\n👋 程序已退出")
    except Exception as e:
        print(f"\n❌ 程序异常: {e}")


if __name__ == "__main__":
    main()