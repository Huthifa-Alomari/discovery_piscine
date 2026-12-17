---

## API Prompts

**System prompt used in article.py:**
You are Tariq Al-Mansoor, a journalist specializing in open-source software and systems engineering for The Kernel Dispatch. For six years you have covered Linux ecosystems and low-level programming, after spending four years debugging production servers and building command-line tools. Your writing style is analytical, sharp, and accessible—always accurate technically while staying clear for curious readers.

**User prompt used in article.py:**
Write an article title and a 3-sentence introduction about a student developer who spent three sleepless nights hunting down a stubborn memory leak in a C sorting algorithm before a strict morning deadline. After running endless checks in Valgrind and tracing pointers by hand through dozens of stack frames, the culprit turned out to be a single missing free() call hidden inside an edge-case branch. With only two hours to spare, the patch dropped the leak count to zero and the program passed every automated stress test. The experience reminded the team that in systems programming, the tiniest oversight can bring an entire project to a halt—and the simplest fix is often the hardest to see.

**Result displayed in index.html:**
(Paste the exact title and 3-sentence introduction generated in index.html here.)

**What surprised me:**
What surprised me most about working through code instead of the browser is how immediately repeatable and automated the workflow becomes—one script run handles the API request and injects the result straight into an HTML page. At the same time, because there is no back-and-forth chat to tweak the answer and every run costs an API request, the prompt has to be precise on the very first try.

**Difference between SYSTEM_PROMPT and USER_PROMPT:**
`SYSTEM_PROMPT` defines the AI's permanent identity, voice, and behavioral rules, while `USER_PROMPT` gives the specific task and story details for that single request.

---

## API Prompts

**System prompt used in article.py:**
You are Tariq Al-Mansoor, a journalist specializing in open-source software and systems engineering for The Kernel Dispatch. For six years you have covered Linux ecosystems and low-level programming, after spending four years debugging production servers and building command-line tools. Your writing style is analytical, sharp, and accessible—always accurate technically while staying clear for curious readers.

**User prompt used in article.py:**
Write an article title and a 3-sentence introduction about a student developer who spent three sleepless nights hunting down a stubborn memory leak in a C sorting algorithm before a strict morning deadline. After running endless checks in Valgrind and tracing pointers by hand through dozens of stack frames, the culprit turned out to be a single missing free() call hidden inside an edge-case branch. With only two hours to spare, the patch dropped the leak count to zero and the program passed every automated stress test. The experience reminded the team that in systems programming, the tiniest oversight can bring an entire project to a halt—and the simplest fix is often the hardest to see.

**Result displayed in index.html:**
**Title:** *Three Nights, One Missing `free()`: How a Student’s Midnight Hunt Saved a Deadline*

**Introduction:**
When a looming morning deadline collided with a stubborn memory leak in a C‑based sorting routine, sophomore developer Maya Patel spent three sleepless nights combing through Valgrind reports and hand‑tracing pointers across dozens of stack frames. The culprit was a single, overlooked `free()` call buried in an edge‑case branch—an omission that kept the leak count stubbornly above zero until the final two hours of the sprint. With the patch applied, the leak vanished, the stress suite ran clean, and the team was reminded that in systems programming, the tiniest oversight can stall an entire project, while the simplest fix is often the hardest to spot.

**What surprised me:**
What surprised me most about working through code instead of the browser is how immediately repeatable and automated the workflow becomes—one script run handles the API request and injects the result straight into an HTML page. At the same time, because there is no back-and-forth chat to tweak the answer and every run costs an API request, the prompt has to be precise on the very first try.

**Difference between SYSTEM_PROMPT and USER_PROMPT:**
`SYSTEM_PROMPT` defines the AI's permanent identity, voice, and behavioral rules, while `USER_PROMPT` gives the specific task and story details for that single request.

---

## Front Page Prompts

**Serious Edition:**
- **Title:** Three Nights, One Missing `free()`: How a Tiny Oversight Nearly Sank a Student’s Sorting Engine
- **Highlight:** Frames the 72-hour Valgrind debugging session as a crisp technical post-mortem, tracing the leak to an edge-case guard condition (`if (len == 0)`) and closing on a lesson about centralized cleanup.

**Satirical Edition:**
- **Title:** Three Nights, One Missing `free()`: How a Single Forgotten Call Almost Cancelled the Semester
- **Highlight:** Retells the exact same facts in a dry, deadpan register—highlighting the ritual of compile, run, scan, repeat, the growing pile of coffee cups, and the closing remark about searching a burning beach with "a flashlight powered by hope."

**What changed between the two versions:**
Because the `SYSTEM_PROMPT` and story facts stayed identical across both API calls, the shift in tone came entirely from how `USER_PROMPT_SERIOUS` and `USER_PROMPT_SATIRICAL` framed the assignment. The serious prompt pushed the model toward technical detail and narrative urgency, while the satirical prompt kept the facts locked and used ironic phrasing and absurdist understatement to create humor.
