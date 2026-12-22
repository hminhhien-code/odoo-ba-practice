import { registry } from "@web/core/registry";

registry.category("web_tour.tours").add("slides_quiz_retake", {
    steps: () => [
        {
            content: "The quiz is completed: retake it",
            trigger: ".o_wslides_js_quiz_container .o_wslides_js_lesson_quiz_retake",
            run: "click",
            expectUnloadPage: true,
        },
        {
            content: "The quiz can be answered again",
            trigger:
                ".o_wslides_js_quiz_container:not(:has(.o_wslides_js_lesson_quiz_retake)) .o_wslides_js_lesson_quiz_submit",
        },
    ],
});
