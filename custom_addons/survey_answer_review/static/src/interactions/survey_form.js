import { patch } from "@web/core/utils/patch";
import { SurveyForm } from "@survey/interactions/survey_form";

patch(SurveyForm.prototype, {
    showCorrectAnswers(correctAnswers, submitPromise, options) {
        super.showCorrectAnswers(...arguments);
        this.showExplanations(submitPromise);
    },

    async showExplanations(submitPromise) {
        const [, result] = await this.waitFor(submitPromise);
        for (const [questionId, explanation] of Object.entries(result.explanations || {})) {
            this.el
                .querySelector(`.o_survey_question[id="${questionId}"] .o_survey_answer_wrapper`)
                ?.insertAdjacentHTML("afterend", explanation);
        }
    },
});
