from manim import *
import random

# def make_die(value, side=1):
#     face = Square(side_length=side, stroke_color=WHITE)
#     patterns = {
#         1: [ORIGIN],
#         2: [0.25 * UL, 0.25 * DR],
#         3: [0.25 * UL, ORIGIN, 0.25 * DR],
#         4: [0.25 * UL, 0.25 * UR, 0.25 * DL, 0.25 * DR],
#         5: [0.25 * UL, 0.25 * UR, ORIGIN, 0.25 * DL, 0.25 * DR],
#         6: [0.25 * UL, 0.25 * UR, 0.25 * LEFT, 0.25 * RIGHT, 0.25 * DL, 0.25 * DR],
#     }
#     pips = VGroup(*[
#         Dot(radius=0.08, color=WHITE).move_to(face.get_center() + offset * side)
#         for offset in patterns[value]
#     ])
#     return VGroup(face, pips)


class Scene1(Scene):
    def construct(self):
        # Create title and subtitle
        title = MathTex(r"\mathcal{S}", font_size=144, color=GOLD_A)
        subtitle = Text("Sample spaces", font_size=36, color=GOLD_B).next_to(title, DOWN)
        
        self.play(Write(title), run_time=3)
        self.wait(2)
        self.play(Write(subtitle), run_time=3)
        self.wait(2)
        self.play(FadeOut(subtitle), run_time=0.5)
        self.wait(2)

        # Create car rectangles for later animation
        car_blue = Rectangle(
            stroke_color=WHITE, stroke_width=2,
            fill_color=BLUE_B, fill_opacity=1,
            height=0.5, width=1
        ).scale(0.5)
        car_red = Rectangle(
            stroke_color=WHITE, stroke_width=2,
            fill_color=RED_A, fill_opacity=1,
            height=1, width=0.5
        ).scale(0.5)

        # Create coordinate axes
        axes = Axes(
            x_length=6, y_length=6,
            x_range=[-3, 3, 1], y_range=[-3, 3, 1],
            axis_config={"include_ticks": False}
        ).to_edge(LEFT, buff=0.5)

        # Define the sample space string on the right
        sample_space_tex = MathTex(
            "S", "=", "\\{", "MM", ",", "MS", ",", "SM", ",", "SS", "\\}",
            font_size=48, color=WHITE
        ).to_edge(RIGHT, buff=0.5)
        
        # Color the paired outcomes and hide them initially
        for i in [3, 5, 7, 9]:
            sample_space_tex[i][0].set_color(BLUE_B)
            sample_space_tex[i][1].set_color(RED_A)
            sample_space_tex[i].set_opacity(0)

        self.play(ReplacementTransform(title, sample_space_tex), run_time=3)
        self.wait(2)
        self.play(Create(axes))

        car_blue.move_to(axes.c2p(-3, 0))
        car_red.move_to(axes.c2p(0, -3))

        self.play(FadeIn(car_blue), FadeIn(car_red), run_time=3)
        self.wait(2)

        # Animate cars meeting at the origin and reveal the first outcome
        self.play(
            car_blue.animate.move_to(axes.c2p(0, 0)),
            car_red.animate.move_to(axes.c2p(0, 0)),
            sample_space_tex[3].animate.set_opacity(1),
            run_time=3
        )
        self.play(car_blue.animate.move_to(axes.c2p(-3, 0)), car_red.animate.move_to(axes.c2p(0, -3)), run_time=0.5)
        self.wait(2)

        # Animate the blue car moving across and reveal the second outcome
        self.play(car_blue.animate.move_to(axes.c2p(3, 0)), sample_space_tex[5].animate.set_opacity(1), run_time=3)
        self.play(car_blue.animate.move_to(axes.c2p(-3, 0)), run_time=0.5)
        self.wait(2)

        # Animate the red car moving across and reveal the third outcome
        self.play(car_red.animate.move_to(axes.c2p(0, 3)), sample_space_tex[7].animate.set_opacity(1), run_time=3)
        self.play(car_red.animate.move_to(axes.c2p(0, -3)), run_time=0.5)
        self.wait(2)

        # Reveal the final outcome
        self.play(sample_space_tex[9].animate.set_opacity(1), run_time=3)
        self.wait(2)

        # Fade out objects and center the sample space
        self.play(FadeOut(car_blue), FadeOut(car_red), FadeOut(axes), run_time=1)
        self.wait(2)
        self.play(sample_space_tex.animate.move_to(ORIGIN).set_font_size(92), run_time=3)
        self.wait(2)
        self.play(FadeOut(Group(*self.mobjects)), run_time=2)

import textwrap

class Scene2(Scene):
    def construct(self):
        
        title = Text("Two Cats", font_size=72, color=WHITE).to_edge(UP, buff=2)
        # Wrap long paragraph to avoid overflowing the frame, then limit width if needed
        long_text = "There are 3 cats: White, Orange and Calico. A couple considers to adopt two cats. What are the possible outcomes?"
        wrapped = "\n".join(textwrap.wrap(long_text, width=55))
        two_cats = Text(wrapped, font_size=42, color=WHITE).next_to(title, DOWN)
        if two_cats.width > 9:
            two_cats.set_width(9)

        calico = ImageMobject("media/images/cat_calico_eyes_fixed.png").scale(0.2).next_to(two_cats, DOWN, buff=.5)
        orange = ImageMobject("media/images/cat_orange_eyes.png").scale(0.2).next_to(calico, LEFT, buff=1)
        white = ImageMobject("media/images/cat_white_eyes.png").scale(0.2).next_to(calico, RIGHT, buff=1)

        self.play(Write(title), run_time=3)
        self.wait(2)
        self.play(Write(two_cats), run_time=3)
        self.play(FadeIn(calico), FadeIn(orange), FadeIn(white), run_time=1)
        self.wait(2)
        self.play(FadeOut(Group(*self.mobjects)), run_time=2)

        SampleSpace = MathTex(r"\mathcal{S}", font_size=144, color=GOLD_A)

        self.play(Write(SampleSpace), run_time=3)

        
        squares = VGroup(*[
            Square(side_length=1, stroke_color=WHITE)
            for _ in range(9)
        ])
        squares.arrange_in_grid(rows=3, cols=3, buff=0.5).move_to(ORIGIN)

        outcomes = [
            "WW", "WO", "WC",
            "OW", "OO", "OC",
            "CW", "CO", "CC",
        ]

        outcome_texts = VGroup(*[
            Text(outcomes[i], font_size=24, color=WHITE).move_to(squares[i].get_center())
            for i in range(9)
        ])

        color_map = {"W": WHITE, "O": ORANGE, "C": GOLD_A}

        for i, text in enumerate(outcome_texts):
            text[0].set_color(color_map[outcomes[i][0]])
            text[1].set_color(color_map[outcomes[i][1]])

        top_labels = VGroup(
            Text("W", font_size=28, color=WHITE).next_to(squares[0], UP, buff=0.2),
            Text("O", font_size=28, color=ORANGE).next_to(squares[1], UP, buff=0.2),
            Text("C", font_size=28, color=GOLD_A).next_to(squares[2], UP, buff=0.2),
        )
        left_labels = VGroup(
            Text("W", font_size=28, color=WHITE).next_to(squares[0], LEFT, buff=0.2),
            Text("O", font_size=28, color=ORANGE).next_to(squares[3], LEFT, buff=0.2),
            Text("C", font_size=28, color=GOLD_A).next_to(squares[6], LEFT, buff=0.2),
        )

            
        self.play(ReplacementTransform(SampleSpace, squares), run_time=3)
        self.play(Write(left_labels), Write(top_labels), run_time=2)
        self.play(Write(outcome_texts), run_time=3)

        problem1 = Text("What are the possible outcomes?", font_size=36, color=WHITE).to_edge(UP, buff=.5)
        
        self.play(Write(problem1), run_time=3)

        sample_space_written = MathTex(
            "S", "=", "\\{", "WW", ",", "WO", ",", "WC", ",", "OW", ",", "OO", ",", "OC", ",", "CW", ",", "CO", ",", "CC", "\\}",
            font_size=32, color=WHITE
        ).to_edge(DOWN, buff=1)

        for i in [3, 5, 7, 9, 11, 13, 15, 17]:
            sample_space_written[i][0].set_color(color_map[outcomes[(i-3)//2][0]])
            sample_space_written[i][1].set_color(color_map[outcomes[(i-3)//2][1]])
            sample_space_written[i].set_opacity(1)
        
        self.play(Write(sample_space_written), run_time=3)

        self.wait(2)

        self.play(FadeOut(sample_space_written), FadeOut(problem1), run_time=2)

        problem2 = Text("One cat is orange, the other is not.", font_size=36, color=WHITE).to_edge(UP, buff=.5)

        highlighted_indices = [1,3,5,7]

        highlights = VGroup(*[
            squares[i].copy().set_fill(GREEN, opacity=0.2).set_stroke(width=3)
            for i in highlighted_indices
        ])

        sample_space_written_2 = MathTex(
            "S", "=", "\\{", "WO", ",", "OW", ",", "OC", ",", "CO", "\\}",
            font_size=32, color=WHITE
        ).to_edge(DOWN, buff=1)

        for i in [3, 5, 7, 9]:
            sample_space_written_2[i][0].set_color(color_map[outcomes[(i-3)//2][0]])
            sample_space_written_2[i][1].set_color(color_map[outcomes[(i-3)//2][1]])
            sample_space_written_2[i].set_opacity(1)

        self.play(Write(problem2), run_time=3)
        self.play(Create(highlights), Write(sample_space_written_2), run_time=3)
        self.play(FadeOut(problem2, highlights, sample_space_written_2), run_time=2)

        problem3 = Text("At least one cat is not orange.", font_size=36, color=WHITE).to_edge(UP, buff=.5)

        highlighted_indices_3 = [0,1,2,3,5,6,7,8]
        highlights_3 = VGroup(*[
            squares[i].copy().set_fill(GREEN, opacity=0.2).set_stroke(width=3)
            for i in highlighted_indices_3
        ])
        sample_space_written_3 = MathTex(
            "S", "=", "\\{", "WW", ",", "WO", ",", "WC", ",", "OW", ",", "OC", ",", "CW", ",", "CO", ",", "CC", "\\}",
            font_size=32, color=WHITE
        ).to_edge(DOWN, buff=1)
        for i in [3, 5, 7, 9, 11, 13, 15, 17]:
            sample_space_written_3[i][0].set_color(color_map[outcomes[(i-3)//2][0]])
            sample_space_written_3[i][1].set_color(color_map[outcomes[(i-3)//2][1]])
            sample_space_written_3[i].set_opacity(1)

        self.play(Write(problem3), run_time=3)
        self.play(Create(highlights_3), Write(sample_space_written_3), run_time=3)
        self.play(FadeOut(Group(*self.mobjects)), run_time=2)

class Die(Scene):
    def construct(self):

        squares = VGroup(*[
            Square(side_length=1, stroke_color=WHITE)
        for _ in range(6)
        ])
        
        squares.arrange_in_grid(rows=2, cols=3, buff=0.5).move_to(ORIGIN)

        pip_patterns = {
            1: [ORIGIN],
            2: [0.25 * UL, 0.25 * DR],
            3: [0.25 * UL, ORIGIN, 0.25 * DR],
            4: [0.25 * UL, 0.25 * UR, 0.25 * DL, 0.25 * DR],
            5: [0.25 * UL, 0.25 * UR, ORIGIN, 0.25 * DL, 0.25 * DR],
            6: [0.25 * UL, 0.25 * UR, 0.25 * LEFT, 0.25 * RIGHT, 0.25 * DL, 0.25 * DR],
        }

        dice = VGroup()
        for value, square in zip(range(1, 7), squares):
            pips = VGroup(*[
                Dot(radius=0.07, color=WHITE).move_to(square.get_center() + offset)
                for offset in pip_patterns[value]
            ])
            dice.add(VGroup(square, pips))

        self.play(Create(dice), run_time=3)
        self.play(dice.animate.arrange(RIGHT, buff=0.1).move_to(ORIGIN), run_time=3)

        SampleSpace = MathTex(r"\mathcal{S}", font_size=98, color=GOLD_A).to_edge(LEFT, buff=1)
        dieNumber = MathTex("S", "=", "\\{", "1", ",", "2", ",", "3", ",", "4", ",", "5", ",", "6", "\\}", font_size=144, color=WHITE).set_color_by_tex("S", GOLD_A)

        self.play(Write(SampleSpace), run_time=3)
        self.play(FadeTransform(VGroup(SampleSpace, dice), dieNumber), run_time=3)

class SetOperators(Scene):
    def construct(self):
            
        A = Circle(color=BLUE_B, fill_opacity=0, stroke_color = BLUE_B, stroke_width=3, radius=1.5).shift(LEFT * 1)
        B = Circle(color=RED_A, fill_opacity=0, stroke_color = RED_A, stroke_width=3, radius=1.5).shift(RIGHT * 1)
        surrounding_square = Rectangle(width=8, height=4, color=WHITE, fill_opacity=0, stroke_width=3)
        self.play(Create(A), Create(B), Create(surrounding_square), run_time=3)
        
        self.wait(2)

        union = Text("A ∪ B", font_size=36, color=WHITE).to_edge(UP, buff=0.5)

        self.play(A.animate.set_fill(BLUE_B, opacity=0.3), B.animate.set_fill(RED_A, opacity=0.3), Write(union),run_time=3)
        self.play(A.animate.set_fill(BLUE_B, opacity=0), B.animate.set_fill(RED_A, opacity=0), FadeOut(union), run_time=3)

        inter = Intersection(A, B, color=GREEN, fill_opacity=0.5, stroke_width=1)
        intersection = Text("A ∩ B", font_size=36, color=WHITE).to_edge(UP, buff=0.5)
        
        self.play(FadeIn(inter), Write(intersection), run_time=3)
        self.play(FadeOut(inter), FadeOut(intersection), run_time=3)
        
        difference = MathTex(r"(A \cup B)'", font_size=36, color=WHITE).to_edge(UP, buff=0.5)        
        union_ab = Union(A.copy(), B.copy())
        outside = Difference(surrounding_square.copy(), union_ab)
        outside.set_fill(GREEN, opacity=0.5)
        
        self.play(FadeIn(outside), Write(difference), run_time=3)
        self.wait()

class MoreDices(Scene):
    def construct(self):
        
        pip_patterns = {
            1: [ORIGIN],
            2: [0.25 * UL, 0.25 * DR],
            3: [0.25 * UL, ORIGIN, 0.25 * DR],
            4: [0.25 * UL, 0.25 * UR, 0.25 * DL, 0.25 * DR],
            5: [0.25 * UL, 0.25 * UR, ORIGIN, 0.25 * DL, 0.25 * DR],
            6: [0.25 * UL, 0.25 * UR, 0.25 * LEFT, 0.25 * RIGHT, 0.25 * DL, 0.25 * DR],
        }

        def make_pips(value, side=1.5, center=ORIGIN):
            return VGroup(*[
                Dot(radius=0.08, color=WHITE).move_to(center + offset * side)
                for offset in pip_patterns[value]
            ])

        result = random.randint(1, 6)
        start = UR * 3
        target = LEFT * 2 + DOWN * 0.5

        face = Square(side_length=1.5, stroke_color=WHITE).move_to(start)
        pips = make_pips(random.randint(1, 6), side=1.5, center=start)
        die = VGroup(face, pips)
        self.add(die)

        roll_values = [random.randint(1, 6) for _ in range(4)] + [result]
        face_changes = []

        for value in roll_values:
            new_pips = make_pips(value, side=1.5, center=face.get_center())
            face_changes.append(ReplacementTransform(pips, new_pips, run_time=0.3))
            die.remove(pips)
            die.add(new_pips)
            pips = new_pips

        self.play(
            die.animate.move_to(target).rotate(4 * PI, about_point=die.get_center()),
            Succession(*face_changes),
            run_time=3,
            rate_func=rate_functions.ease_out_cubic,
        )

        result_text = Text(f"Result: {result}", font_size=56, color=GOLD_A).next_to(die, UP)
        self.play(FadeIn(result_text, shift=UP), run_time=1.5)
        self.wait(2)