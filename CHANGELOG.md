# Changelog

[Current Draft]: https://github.com/RoboCupAtHome/RuleBook/compare/2026.2..HEAD
[2027.1-pre]: https://github.com/RoboCupAtHome/RuleBook/compare/2026.2..2027.1-pre
[2026.2]: https://github.com/RoboCupAtHome/RuleBook/compare/2026.1..2026.2
[2026.1]: https://github.com/RoboCupAtHome/RuleBook/compare/2025.1..2026.1
[2025.1]: https://github.com/RoboCupAtHome/RuleBook/compare/2024.2..2025.1
[2024.2]: https://github.com/RoboCupAtHome/RuleBook/compare/2024.1..2024.2
[2024.1]: https://github.com/RoboCupAtHome/RuleBook/compare/2023.2..2024.1
[2023.2]: https://github.com/RoboCupAtHome/RuleBook/compare/2023.1..2023.2
[2023.1]: https://github.com/RoboCupAtHome/RuleBook/compare/2019.v1..2023.1


All notable changes to this project will be documented in this file.

## Rulebook [Current Draft]

## Rulebook (2017.1 prerelease)[2027.1-pre] - 2026-12-21

* [#1078](https://github.com/RoboCupAtHome/RuleBook/pull/1078) Update the **Total score** calculation
  * The Total score is now calculated as the sum of the Tests score and the Finals score, replacing the previous explicit 50/50 weighting system.
  * The Finals scoresheet will be calibrated so that a strong Finals performance contributes approximately as much as the combined score of the four regular tasks. This is intended to maintain a balanced influence of the Finals.
  * Teams that do not qualify for the Finals will receive a Finals score of zero.
  * In the event of a tie in the Total score, the team with the higher Finals score will rank higher.
* [#1071](https://github.com/RoboCupAtHome/RuleBook/pull/1071) Rework **Finals** into a medley of the regular tests
  * Four rooms each host a station with an excerpt of **Pick and Place**, **Doing Laundry**, **GPSR**, and the **Human Robot Interaction Challenge**. The robot freely chooses which stations to attend and in which order.
  * Stations are balanced to award roughly the same points and take roughly the same time for their first completion.
  * Repeating a skill within a station awards only 25% of its points, to reward showing a broad range of capabilities.
  * The show must go on rule now restarts the robot at its current station; restarts are unlimited, each incurring a penalty, and HRI and GPSR interactions may be reattempted, keeping the best attempt.
* [#1069](https://github.com/RoboCupAtHome/RuleBook/pull/1069) Clarification for penalty application
  * Generalize the rule so that penalties usually only reduce points scored after the penalty is incurred.
* [#1068](https://github.com/RoboCupAtHome/RuleBook/pull/1068) Rework **Human Robot Interaction Challenge**
  * Reorganized the challenge into multiple scenarios distributed across the arena rooms.
  * The robot decides which scenarios to attempt and in which order.
  * Added guidelines for handling volunteer errors.
* [#1064](https://github.com/RoboCupAtHome/RuleBook/pull/1064) Update **GPSR** with command category selection and revised scoring
  * Introduce ten defined command categories covering information, perception, human interaction, object manipulation, and domestic-environment interaction.
  * Before each test, teams select at least three categories for their command pool. The three commands are generated from three different selected categories; missing or invalid selections default to all categories.
  * Introduce the Category Coverage Factor, which scales command-solving points according to the proportion of available categories selected by the team.
  * Rebalance the scoresheet: remove plan-demonstration points, increase command-solving points, adjust speech-understanding penalties, and increase the interleaved-task reward.
  * Add dynamic command adaptation as an optional goal, requiring the robot to respond to an interruption and execute an updated command.
  * Require commands to be received through spoken interaction and remove the option and penalty for bypassing speech recognition.
  * Clarify the category-submission procedure, command-generation timing, Instruction Point announcement, and referee and OC responsibilities.
* [#1062](https://github.com/RoboCupAtHome/RuleBook/pull/1062) Laundry updates:
  * Expanded the setup and to include trousers
  * Start the tasks with a flattened T-shirt already on the table.
* [#1059](https://github.com/RoboCupAtHome/RuleBook/pull/1059) Remove **Restaurant**
  * The task did not align with the new stageless format. Previously run only once, it required complex scheduling and had qualification barriers in 2026.
  * Robot skills tested in Restaurant will be integrated into other tasks in the future
* [#1056](https://github.com/RoboCupAtHome/RuleBook/pull/1056) Improve the **Restart Rule** and setup timing
  * During a restart, the robot is moved to the entrance inside the arena instead of outside it.
  * The next team may begin setup once the previous robot enters the arena for its task, and must be ready within 30 seconds after the preceding task ends, reducing delays between attempts.

## Rulebook [2026.2] - 2026-05-??

* [1048](https://github.com/RoboCupAtHome/RuleBook/pull/1048) Clarify ruling on tool use during test
  * Starting with tool in hand counts as different robot configuration. This means it counts as a second robot and needs to pass Inspection. The container for **Restaurant** remains an exception to this.
* [#1047](https://github.com/RoboCupAtHome/RuleBook/pull/1047) **Doing Laundry** Add appendix for scoring folding
* [#1046](https://github.com/RoboCupAtHome/RuleBook/pull/1046) Reduce overall scores in **Restaurant**
  * Add first pick/place bonus to encourage manipulation
* [#1038](https://github.com/RoboCupAtHome/RuleBook/pull/1038) Adjustments for **Finals**
  * additional task: move laundry basket near the washing machine
  * reduce points for closing
* [#1037](https://github.com/RoboCupAtHome/RuleBook/pull/1037) Add environment change penalty to **Doing Laundry**
* [#1035](https://github.com/RoboCupAtHome/RuleBook/pull/1035)[#1036](https://github.com/RoboCupAtHome/RuleBook/pull/1036)[#1042](https://github.com/RoboCupAtHome/RuleBook/pull/1042)[#1043](https://github.com/RoboCupAtHome/RuleBook/pull/1043)[#1044](https://github.com/RoboCupAtHome/RuleBook/pull/1044)[#1045](https://github.com/RoboCupAtHome/RuleBook/pull/1045) Various rule improvements and clarifications
* [#1034](https://github.com/RoboCupAtHome/RuleBook/pull/1034) Robot interactions are now always scored by the person interacting with the robot.
  * e.g. it is often hard for the referees to understand if the robot says the correct information or held eye contact
* [#1033](https://github.com/RoboCupAtHome/RuleBook/pull/1033) Time limit for **Human Robot Interaction Challenge** is now always 7 minutes regardless of door opening.
* [#1025](https://github.com/RoboCupAtHome/RuleBook/pull/1025) Updates to **Pick and Place Challenge**
  * Added side table with two common items (worldwide available set). Robots may choose to pick these instead of the objects on the dining table and store them in the cabinet with a small penalty (simpler and known in advance).
  * Added human assistance penalty for requesting environment changes (move chairs or decorations). Penalty is per item moved (per chair or per set of decorations)
* [#1023](https://github.com/RoboCupAtHome/RuleBook/pull/1023) **Restaurant** order is now capped at 2 items. Decreased penalties where robot asked for customer location info (not guided).
* [#1021](https://github.com/RoboCupAtHome/RuleBook/pull/1021) **Doing Laundry** improvements
  * changes in **Doing Laundry** procedure and scoring
  * No points for simple pick and place: now onetime score for picking a single clothing piece from basket
  * Penalties for dropping clothing
  * Higher score for first folded item
  * Specific HumanAssistance penalty for arranging or flattening the clothing before folding.
* [#1021](https://github.com/RoboCupAtHome/RuleBook/pull/1021) Improve scoresheets
  * remove bonus goal rulings, most objectives can be obtained at any time, unless task specific remarks.
* [#1022](https://github.com/RoboCupAtHome/RuleBook/pull/1022) Add missing **Restaurant** restart rulings.
* [#1024](https://github.com/RoboCupAtHome/RuleBook/pull/1024) Remove cabinet door closing from finals
  * Doors no longer requirement for LOC. Will be added as additional goal if available.
* [#1017](https://github.com/RoboCupAtHome/RuleBook/pull/1017) Added common objects always used during competition
  * e.g. red bull can, pringles can, rubiks cube and colgate toothpaste box were selected due to their availability worldwide.
  * Explicit mention allows teams to acquire and prepare for these objects without buying the full ycb dataset
* [#1018](https://github.com/RoboCupAtHome/RuleBook/pull/1018) Updated start signal rulings.
  * The manual start signal is now explicitly used during inspection 
* [#1019](https://github.com/RoboCupAtHome/RuleBook/pull/1019) Updated number of teams qualified for Finals
  * With the removal of the sub-leagues more teams fit in the schedule of the finals
  * Added clarification that **Restaurant** is only run once
  * Added **Restaurant** may require registration/qualification
* [#1010](https://github.com/RoboCupAtHome/RuleBook/pull/1010) Add handover rulings to **Human Robot Interaction Challenge**
* [#1008](https://github.com/RoboCupAtHome/RuleBook/pull/1008) Fix inconsistencies in scenario description and league requirements
* [#1012](https://github.com/RoboCupAtHome/RuleBook/pull/1012) Improve *following the host* description
* [#1007](https://github.com/RoboCupAtHome/RuleBook/pull/1007) Fix wrong 'not attending penalty' in penalty section
* [#1009](https://github.com/RoboCupAtHome/RuleBook/pull/1009) Removed some SPL mentions

## Rulebook [2026.1] - 2025-12-01

* [#998](https://github.com/RoboCupAtHome/RuleBook/pull/998) Update **GPSR**
  * Add rephrasing by llm and corresponding rulings.
  * Removed non-expert operator as rephrasing is now included.
* [#999](https://github.com/RoboCupAtHome/RuleBook/pull/999) Update **Final**
  * Just add rulings - **Final** still uses old EGPSR Task Rulings
* [#994](https://github.com/RoboCupAtHome/RuleBook/pull/994): New Task **Pick and Place Challenge**
  * Combines aspects of **Storing Groceries**, **Serve Breakfast** and **Clean the Table**
  * Robot is free to choose what parts to solve.
* [#995](https://github.com/RoboCupAtHome/RuleBook/pull/995): Rename **Receptionist** → **Human Robot Interaction Challenge**
  * Removed predetermined list of names and drinks; now any English name can be chosen.
  * Removed drink location requirement, as object recognition is not the task focus.
  * Added a short following (“help me carry”) procedure at the end.
  * Added doorbell/knock recognition.
* [#997](https://github.com/RoboCupAtHome/RuleBook/pull/997): Removed QR codes from Rulebook.
  * Showing QR code is too unnatural.
  * added clarifications to natural alternative HRI (i.e. touchscreens)
* [#990](https://github.com/RoboCupAtHome/RuleBook/pull/990): New Restart Rule
  * A restart no longer requires requeuing. Instead the team immediately continues with the second attempt.
  * Test time continues running, and the team must resume the test within 1 minute.
  * All points scored before the restart are voided.
* [#990](https://github.com/RoboCupAtHome/RuleBook/pull/990): Remove Stage system
  * The stage system was removed to simplify the competition format.
  * Previously, only a subset of teams advanced to later stages, which limited participation and reduced the number of runs per team. In the new format, all teams compete in the same set of tasks across multiple days, ensuring more consistent evaluation.
  * The new structure also allows teams to demonstrate progress and improve their performance over the course of the competition.
  * The number of tasks was reduced to four (repeated each day) plus the Restaurant test.
    * Removed **EGPSR**
    * Removed **Help me Carry**
  * A goal is to reduce unnecessary repetition of skills across tasks, making each task more meaningful and distinct.
* [#987](https://github.com/RoboCupAtHome/RuleBook/pull/987): Merge both leagues - Remove DSPL. 
  * A single, unified RoboCup@Home league takes effect immediately. 
* [#969](https://github.com/RoboCupAtHome/RuleBook/pull/969): Remove optional Tray in **Clean the Table**

## Rulebook [2025.1] - 2025-04-14
* [#946](https://github.com/RoboCupAtHome/RuleBook/pull/946), [#947](https://github.com/RoboCupAtHome/RuleBook/pull/947): Various small scoring changes.
  * **Receptionist**: : Test time now starts only after the first person enters the arena or two minutes after the start signal, allowing up to two extra minutes to open the door for the first guest.
* [#943](https://github.com/RoboCupAtHome/RuleBook/pull/943): New HRI task **Give Me A Hand** replacing Stickler. See the pull request for full details.
* [#938](https://github.com/RoboCupAtHome/RuleBook/pull/938): Expanded problem set for **EGPSR**.
  * Increased the number of generated problems to boost audience engagement.
  * Repeatedly solving the same category now awards fewer points.
  * Setup generator moved to [RoboCupAtHome/CommandGenerator](https://github.com/RoboCupAtHome/CommandGenerator).
* [#928](https://github.com/RoboCupAtHome/RuleBook/pull/928): New **Finals** format introduced. Check out the pull request for the rationale.
  * Finals are now task-like instead of a presentation.
  * Based on **EGPSR**, with the addition of opening and closing doors (arena, cabinet, and dishwasher).
* [#921](https://github.com/RoboCupAtHome/RuleBook/pull/921):  New Robot restart procedure during challenges.
  * Teams may request one restart per attempt, subject to a 30-second penalty. 
  * Restart requires the team to leave the arena, requeue, and restart within their remaining time.
* [#935](https://github.com/RoboCupAtHome/RuleBook/pull/935): Add additional tasks to storing groceries.
  * Use of both cabinet doors required.
  * Add refilling storage containers (pouring).
  * Add grasping from the shopping bag.
  * Increase time limit to 7 minutes.
* [#936](https://github.com/RoboCupAtHome/RuleBook/pull/936): Extend **Clean the Table**.
  * Put drink items into trash.
  * Wipe the table under drinks.
  * Miscellaneous scoring changes.
* [#933](https://github.com/RoboCupAtHome/RuleBook/pull/933): Remove **Serve Breakfast** task to optimize Stage 1 schedule.
* [#920](https://github.com/RoboCupAtHome/RuleBook/pull/920): DSPL: Mounted microphones now permitted on the HSR robot.
* [#922](https://github.com/RoboCupAtHome/RuleBook/pull/922): Removed bonus for perceived social intelligence, as the evaluation was impractical at RoboCup.
* [#917](https://github.com/RoboCupAtHome/RuleBook/pull/917): Reverted the split between Rulebook and Organization document.
* [#887](https://github.com/RoboCupAtHome/RuleBook/pull/887): Discontinued the **Social Standard Platform League**.
  * Low participation levels.
  * Former SSPL teams may now join the Open Platform League (OPL) and modify their robots.
* [#903](https://github.com/RoboCupAtHome/RuleBook/pull/903): Rename **Carry My Luggage** to **Help Me Carry**.
* [#908](https://github.com/RoboCupAtHome/RuleBook/pull/908): Remove the possibility of doing other tasks during the **GPSR** slot.

## Rulebook [2024.2] - 2024-05-03
Updated release based on German Open feedback.
* [#862](https://github.com/RoboCupAtHome/RuleBook/pull/862): Storing Groceries
* [#863](https://github.com/RoboCupAtHome/RuleBook/pull/863): Receptionist
* [#864](https://github.com/RoboCupAtHome/RuleBook/pull/864): Carry my Luggage
* [#865](https://github.com/RoboCupAtHome/RuleBook/pull/865): GPSR
* [#866](https://github.com/RoboCupAtHome/RuleBook/pull/866): Restaurant
* [#867](https://github.com/RoboCupAtHome/RuleBook/pull/867): Stickler for the Rules
* [#868](https://github.com/RoboCupAtHome/RuleBook/pull/868): EGPSR
* [#869](https://github.com/RoboCupAtHome/RuleBook/pull/869): Serve Breakfast
* [#870](https://github.com/RoboCupAtHome/RuleBook/pull/870): Scoresheet cleanup

## Rulebook [2024.1] - 2024-03-05
* split document into Rulebook and Organization document [(PR)](https://github.com/RoboCupAtHome/RuleBook/pull/831)
  * RoboCup@Home Rulebook: Rules and Regulations for the competition.
  * RoboCup@Home Organization document: Rules and Regulations on the organization of the competition
* [New Command Generator for GPSR](https://github.com/johaq/CommandGenerator/tree/master)
* updated Task: EGPSR [(PR)](https://github.com/RoboCupAtHome/RuleBook/pull/844)
  * Robot has to restore the default arena state and requests
* add a social survey in restaurant and receptionist tasks [(PR)](https://github.com/RoboCupAtHome/RuleBook/pull/839)
* requesting Deus Ex Machina assistance now requires the robot to show its perception [(PR)](https://github.com/RoboCupAtHome/RuleBook/pull/838)
* small scoring items for attempting tasks, and more consistent scoring between tests [(PR)](https://github.com/RoboCupAtHome/RuleBook/pull/843)
