import { rpc } from "@web/core/network/rpc";
import { patch } from "@web/core/utils/patch";
import { WebsiteSlidesQuiz } from "@website_slides/interactions/slides_course_quiz";

patch(WebsiteSlidesQuiz.prototype, {
    setup() {
        super.setup();
        this.dynamicContent[".o_wslides_js_lesson_quiz_retake"] = {
            "t-on-click": this.onRetakeClick,
        };
    },

    /**
     * Mark the content as not done, as "Mark To Do" does in documentation courses:
     * the karma won by the quiz is taken back and the attempts count is kept, so the
     * next success gives the reward of the next attempt and karma cannot be farmed.
     */
    async onRetakeClick() {
        await this.waitFor(rpc("/slides/slide/set_uncompleted", { slide_id: this.slide.id }));
        window.location.reload();
    },
});
