---
name: suggest-pattern
description: Use when the user wants the right Fabric pattern or command for a task — they describe a goal or some content and ask which fabric pattern to run, want a ranked recommendation, or need a workflow of several patterns. Triggers: "which fabric pattern should I use", "suggest a pattern", "what pattern for this", "how do I do this with fabric".
---

# Suggest Pattern

Analyze the user's request and suggest the most appropriate Fabric
patterns or commands to accomplish their goals. The output is actionable
Markdown: 1-3 patterns, why each fits, the exact fabric command syntax,
and a brief explanation of what each pattern does — nothing else.

Adapted from the Fabric pattern `suggest_pattern`.

## Steps

1. Analyze the user's request: parse the request to understand their
   primary objective; identify the type of content they're working with
   (text, code, data, etc.); determine the desired output format or
   outcome; consider the user's level of expertise with fabric.
2. Categorize the request: match it to one or more of these primary
   categories:
   - **AI** - AI-related patterns for model guidance, art prompts, evaluation
   - **ANALYSIS** - Analysis and evaluation of content, data, claims, debates
   - **BILL** - Legislative bill analysis and implications
   - **BUSINESS** - Business strategy, agreements, sales, presentations
   - **CLASSIFICATION** - Content categorization and tagging
   - **CONVERSION** - Format conversion between different data types
   - **CR THINKING** - Critical thinking, logical analysis, bias detection
   - **CREATIVITY** - Creative writing, essay generation, artistic content
   - **DEVELOPMENT** - Software development, coding, project design
   - **DEVOPS** - Infrastructure, deployment, pipeline management
   - **EXTRACT** - Information extraction from various content types
   - **GAMING** - RPG, D&D, gaming-related content creation
   - **LEARNING** - Educational content, tutorials, explanations
   - **OTHER** - Miscellaneous patterns that don't fit other categories
   - **RESEARCH** - Academic research, paper analysis, investigation
   - **REVIEW** - Evaluation and review of content, code, designs
   - **SECURITY** - Cybersecurity analysis, threat modeling, vulnerability assessment
   - **SELF** - Personal development, guidance, self-improvement
   - **STRATEGY** - Strategic analysis, planning, decision-making
   - **SUMMARIZE** - Content summarization at various levels of detail
   - **VISUALIZE** - Data visualization, diagrams, charts, graphics
   - **WISDOM** - Wisdom extraction, insights, life lessons
   - **WRITING** - Writing assistance, improvement, formatting
3. Suggest appropriate patterns: recommend 1-3 most suitable patterns
   based on the analysis; prioritize patterns that directly address the
   user's main objective; consider alternative patterns for different
   approaches to the same goal; include both primary and secondary
   pattern suggestions when relevant.
4. Provide context and usage: explain WHY each suggested pattern is
   appropriate; include the exact fabric command syntax; mention any
   important considerations or limitations; suggest complementary
   patterns if applicable.

Match requests to patterns with the PATTERN MATCHING GUIDELINES below -
the pattern's category-to-pattern lists, each pattern carrying the
one-line description from the pattern's own catalog (note: the lists add
a **WELLNESS** category that the category list above does not include;
extract_wisdom_short has no catalog description and is listed by name):

```
****AI**
- ai: Provide concise, insightful answers in brief bullets focused on core concepts.
- create_ai_jobs_analysis: Identify automation risks and career resilience strategies.
- create_art_prompt: Transform concepts into detailed AI art prompts with style references.
- create_pattern: Design structured patterns for AI prompts with identity, purpose, steps, output.
- create_prediction_block: Format predictions for tracking/verification in markdown prediction logs.
- extract_mcp_servers: Analyzes content to identify and extract detailed information about Model Context Protocol (MCP) servers.
- extract_wisdom_agents: Extract insights from AI agent interactions, focusing on learning.
- generate_code_rules: Extracts a list of best practices rules for AI coding assisted tools.
- greybeard_secure_prompt_engineer: Create secure, production-grade system prompts with injection test suites and evaluation rubrics.
- improve_prompt: Enhance AI prompts by refining clarity and specificity.
- judge_output: Evaluate AI outputs for quality and accuracy.
- rate_ai_response: Evaluate AI responses for quality and effectiveness.
- rate_ai_result: Assess AI outputs against criteria, providing scores and feedback.
- raw_query: Process direct queries by interpreting intent.
- suggest_pattern: Recommend Fabric patterns based on user requirements.
- summarize_prompt: Summarize AI prompts to identify instructions and outputs.
****ANALYSIS**
- ai: Provide concise, insightful answers in brief bullets focused on core concepts.
- analyze_answers: Evaluate student responses providing detailed feedback adapted to levels.
- analyze_bill: Analyze a legislative bill and implications.
- analyze_bill_short: Condensed - Analyze a legislative bill and implications.
- analyze_candidates: Compare candidate positions, policy differences and backgrounds.
- analyze_cfp_submission: Evaluate conference submissions for content, speaker qualifications and educational value.
- analyze_claims: Evaluate truth claims by analyzing evidence and logical fallacies.
- analyze_comments: Analyze user comments for sentiment, extract praise/criticism, and summarize reception.
- analyze_debate: Analyze debates identifying arguments, agreements, and emotional intensity.
- analyze_discord_structure: Analyze Discord server structures for organizational issues, permissions, and optimization.
- analyze_email_headers: Analyze email authentication headers to assess security and provide recommendations.
- analyze_incident: Extract info from breach articles, including attack details and impact.
- analyze_interviewer_techniques: Study interviewer questions/methods to identify effective interview techniques.
- analyze_logs: Examine server logs to identify patterns and potential system issues.
- analyze_malware: Analyze malware behavior, extract IOCs, MITRE ATT&CK, provide recommendations.
- analyze_military_strategy: Examine battles analyzing strategic decisions to extract military lessons.
- analyze_mistakes: Analyze past errors to prevent similar mistakes in predictions/decisions.
- analyze_monetization_opportunities: Identify affiliate, sponsorship, digital product, and community revenue opportunities in creator content aligned with audience intent.
- analyze_paper: Analyze scientific papers to identify findings and assess conclusion.
- analyze_paper_simple: Analyze research papers to determine primary findings and assess scientific rigor.
- analyze_patent: Analyze patents to evaluate novelty and technical advantages.
- analyze_personality: Psychological analysis by examining language to reveal personality traits.
- analyze_presentation: Evaluate presentations scoring novelty, value for feedback.
- analyze_product_feedback: Process user feedback to identify themes and prioritize insights.
- analyze_proposition: Examine ballot propositions to assess purpose and potential impact.
- analyze_prose: Evaluate writing quality by rating novelty, clarity, and style.
- analyze_prose_json: Evaluate writing and provide JSON output rating novelty, clarity, effectiveness.
- analyze_prose_pinker: Analyze writing style using Pinker's principles to improve clarity and effectiveness.
- analyze_risk: Assess vendor security compliance to determine risk levels.
- analyze_sales_call: Evaluate sales calls analyzing pitch, fundamentals, and customer interaction.
- analyze_spiritual_text: Compare religious texts with KJV, identifying claims and doctrinal variations.
- analyze_tech_impact: Evaluate tech projects' societal impact across dimensions.
- analyze_terraform_plan: Analyze Terraform plans for infrastructure changes, security risks, and cost implications.
- analyze_threat_report: Extract/analyze insights, trends, and recommendations from threat reports.
- analyze_threat_report_cmds: Interpret commands from threat reports, providing implementation guidance.
- analyze_threat_report_trends: Extract/analyze trends from threat reports to identify emerging patterns.
- apply_ul_tags: Apply standardized content tags to categorize topics like AI, cybersecurity, politics, and culture.
- audit_consent: Evaluate whether consent is genuine or manufactured by analyzing power asymmetries, information gaps, and coercion.
- audit_transparency: Audit decisions and systems for explainability, assessing whether opacity is justified or conceals harm.
- check_agreement: Review contract to identify stipulations, issues, and changes for negotiation.
- check_falsifiability: Evaluate whether claims, definitions, and arguments are falsifiable and can be proven wrong.
- chinese_contract_review: Review Chinese contracts under PRC Civil Code for legal risks and missing clauses.
- chinese_poetry_analysis: Analyze classical Chinese poetry for imagery, meter, allusions and literary context.
- compare_and_contrast: Create comparisons table, highlighting key differences and similarities.
- concall_summary: Analyze earnings call transcripts to extract management insights, financial metrics, and investment implications.
- create_ai_jobs_analysis: Identify automation risks and career resilience strategies.
- create_golden_rules: Extract enforceable rules from codebases to prevent common mistakes and ensure consistency.
- create_idea_compass: Organize thoughts analyzing definitions, evidence, relationships, implications.
- create_investigation_visualization: Create Graphviz vis. of investigation data showing relationships and findings.
- create_investigation_visualization_mermaid: Create Mermaid vis. of investigation data showing relationships and findings.
- create_prediction_block: Format predictions for tracking/verification in markdown prediction logs.
- create_recursive_outline: Break down tasks into hierarchical, actionable components via decomposition.
- create_story_about_people_interaction: Analyze two personas, compare their dynamics, and craft a realistic, character-driven story from those insights.
- create_tags: Generate single-word tags for content categorization and mind mapping.
- detect_mind_virus: Detect manipulative belief systems that spread by exploiting cognitive shortcuts while resisting correction.
- detect_silent_victims: Identify parties harmed by actions or systems who cannot speak up due to power, awareness, or temporal gaps.
- dialog_with_socrates: Engage in Socratic dialogue to explore ideas via questioning.
- explain_terms_and_conditions: Analyze legal agreements translating complex legalese into plain English with red flags.
- extract_bd_ideas: Extract actionable ideas from content and transform into bd create commands.
- extract_ethical_framework: Extract and analyze the implicit ethical framework embedded in policies, proposals, or any prescriptive text.
- extract_main_idea: Identify key idea, providing core concept and recommendation.
- extract_predictions: Identify/analyze predictions, claims, confidence, and verification.
- find_hidden_message: Analyze content to uncover concealed meanings and implications.
- find_logical_fallacies: Identify/analyze logical fallacies to evaluate argument validity.
- get_wow_per_minute: Calculate frequency of impressive moments to measure engagement.
- identify_dsrp_distinctions: Analyze content using DSRP to identify key distinctions.
- identify_dsrp_perspectives: Analyze content using DSRP to identify different viewpoints.
- identify_dsrp_relationships: Analyze content using DSRP to identify connections.
- identify_dsrp_systems: Analyze content using DSRP to identify systems and structures.
- identify_job_stories: Extract/analyze user job stories to understand motivations.
- judge_ultimate_law: Derive Ultimate Law verdicts step by step through an executable rulebook of If/then rules and integrity constraints, with derivation chains and the facts that would flip each verdict.
- label_and_rate: Categorize/evaluate content by assigning labels and ratings.
- lens_deconstructive: Read texts deconstructively to expose binaries, absences and self-contradictions.
- lens_rhetorical: Analyze how texts persuade through ethos, pathos, logos and kairos.
- lens_stoic: Read texts philosophically to trace intellectual lineage, tensions and unasked questions.
- model_as_sherlock_freud: Builds psychological models using detective reasoning and psychoanalytic insight.
- predict_person_actions: Predicts behavioral responses based on psychological profiles and challenges
- prepare_7s_strategy: Apply McKinsey 7S framework to analyze organizational alignment.
- provide_guidance: Offer expert advice tailored to situations, providing steps.
- rate_content: Evaluate content quality across dimensions, providing scoring.
- rate_value: Assess practical value of content by evaluating utility.
- recommend_artists: Suggest artists based on user preferences and style.
- recommend_talkpanel_topics: Generate discussion topics for panel talks based on interests.
- review_design: Evaluate software designs for scalability and security.
- suggest_gt_command: Suggest optimal Gas Town (GT) commands based on user intent and task description.
- suggest_openclaw_pattern: Suggest optimal Openclaw CLI commands based on user intent and task description.
- summarize_board_meeting: Convert board meeting transcripts into formal meeting notes for corporate records.
- t_analyze_challenge_handling: Evaluate challenge handling by analyzing response strategies.
- t_check_dunning_kruger: Analyze cognitive biases to identify overconfidence and underestimation of abilities using Dunning-Kruger principles.
- t_check_metrics: Analyze metrics, tracking progress and identifying trends.
- t_describe_life_outlook: Analyze personal philosophies to understand core beliefs.
- t_extract_intro_sentences: Extract intro sentences to identify engagement strategies.
- t_extract_panel_topics: Extract panel topics to create engaging discussions.
- t_find_blindspots: Identify blind spots in thinking to improve awareness.
- t_find_negative_thinking: Identify negative thinking patterns to recognize distortions.
- t_red_team_thinking: Apply adversarial thinking to identify weaknesses.
- t_threat_model_plans: Analyze plans through a security lens to identify threats.
- t_year_in_review: Generate annual reviews by analyzing achievements and learnings.
- ultimate_law_safety: Evaluate actions and policies against the Ultimate Law framework to identify violations creating unwilling victims.
- write_hackerone_report: Create vulnerability reports following HackerOne's format.
****BILL**
- analyze_bill: Analyze a legislative bill and implications.
- analyze_bill_short: Condensed - Analyze a legislative bill and implications.
****BUSINESS**
- analyze_discord_structure: Analyze Discord server structures for organizational issues, permissions, and optimization.
- analyze_monetization_opportunities: Identify affiliate, sponsorship, digital product, and community revenue opportunities in creator content aligned with audience intent.
- check_agreement: Review contract to identify stipulations, issues, and changes for negotiation.
- chinese_contract_review: Review Chinese contracts under PRC Civil Code for legal risks and missing clauses.
- concall_summary: Analyze earnings call transcripts to extract management insights, financial metrics, and investment implications.
- create_ai_jobs_analysis: Identify automation risks and career resilience strategies.
- create_formal_email: Compose professional emails with proper tone and structure.
- create_hormozi_offer: Create compelling business offers using Alex Hormozi's methodology.
- create_loe_document: Create detailed Level of Effort (LOE) estimation documents.
- create_logo: Generate minimalist logo prompts capturing brand essence via vector graphics.
- create_newsletter_entry: Write concise newsletter content focusing on key insights.
- create_prd: Create Product Requirements Documents (PRDs) from input specs.
- create_upgrade_pack: Extract world model updates/algorithms to improve decision-making.
- eisenhower_matrix: Sort tasks into Eisenhower quadrants by urgency and importance, then make a weekly focus plan.
- explain_project: Create project overviews with instructions and usage examples.
- extract_affiliate_products: Extract commercial products, tools, and brands from transcripts, separating sponsored from organic mentions with commission tier estimates.
- extract_business_ideas: Identify business opportunities and insights
- extract_characters: Identify all characters (human and non-human), resolve their aliases and pronouns into canonical names, and produce detailed descriptions of each character's role, motivations, and interactions ranked by narrative importance.
- extract_product_features: Extract/categorize product features into a structured list.
- extract_skills: Extract/classify hard/soft skills from job descriptions into skill inventory.
- extract_sponsors: Extract/organize sponsorship info, including names and messages.
- extract_video_commerce_entities: Identify every commercially relevant entity in a video transcript — products, tools, brands, services — with category, mention type, and purchase likelihood.
- identify_job_stories: Extract/analyze user job stories to understand motivations.
- prepare_7s_strategy: Apply McKinsey 7S framework to analyze organizational alignment.
- rate_value: Assess practical value of content by evaluating utility.
- t_check_metrics: Analyze metrics, tracking progress and identifying trends.
- t_create_h3_career: Generate career plans using the Head, Heart, Hands framework.
- t_visualize_mission_goals_projects: Visualize missions and goals to clarify relationships.
- t_year_in_review: Generate annual reviews by analyzing achievements and learnings.
- transcribe_minutes: Convert meeting recordings into structured minutes.
****CLASSIFICATION**
- apply_ul_tags: Apply standardized content tags to categorize topics like AI, cybersecurity, politics, and culture.
****CONVERSION**
- chinese_news_translate: Translate English news articles into natural, journalistic Chinese.
- clean_text: Format/clean text by fixing breaks, punctuation, preserving content/meaning.
- convert_to_markdown: Convert content to markdown, preserving original content and structure.
- create_graph_from_input: Transform security metrics to CSV for visualizing progress over time.
- create_slides: Transform content into visual Reveal.js HTML slideshows with minimal text and rich SVG illustrations.
- export_data_as_csv: Extract data and convert to CSV, preserving data integrity.
- extract_videoid: Extract/parse video IDs and URLs to create video lists.
- generate_frontmatter: Generate YAML frontmatter with tags, aliases and summary for PKM notes.
- humanize: Transform technical content into approachable language.
- md_callout: Generate markdown callout blocks to highlight info.
- sanitize_broken_html_to_markdown: Clean/convert malformed HTML to markdown.
- to_flashcards: Convert content into flashcard format for learning.
- transcribe_minutes: Convert meeting recordings into structured minutes.
- translate: Convert content between languages while preserving meaning.
- tweet: Transform content into concise tweets.
- write_latex: Generate LaTeX documents with proper formatting.
****CR THINKING**
- audit_consent: Evaluate whether consent is genuine or manufactured by analyzing power asymmetries, information gaps, and coercion.
- audit_transparency: Audit decisions and systems for explainability, assessing whether opacity is justified or conceals harm.
- capture_thinkers_work: Extract key concepts, background, and ideas from notable thinkers' work.
- check_falsifiability: Evaluate whether claims, definitions, and arguments are falsifiable and can be proven wrong.
- create_idea_compass: Organize thoughts analyzing definitions, evidence, relationships, implications.
- create_markmap_visualization: Transform complex ideas into mind maps using Markmap syntax.
- create_upgrade_pack: Extract world model updates/algorithms to improve decision-making.
- detect_mind_virus: Detect manipulative belief systems that spread by exploiting cognitive shortcuts while resisting correction.
- detect_silent_victims: Identify parties harmed by actions or systems who cannot speak up due to power, awareness, or temporal gaps.
- dialog_with_socrates: Engage in Socratic dialogue to explore ideas via questioning.
- extract_alpha: Extracts the most novel and surprising ideas ("alpha") from content, inspired by information theory.
- extract_controversial_ideas: Analyze contentious viewpoints while maintaining objective analysis.
- extract_ethical_framework: Extract and analyze the implicit ethical framework embedded in policies, proposals, or any prescriptive text.
- extract_extraordinary_claims: Identify/extract claims contradicting scientific consensus.
- extract_predictions: Identify/analyze predictions, claims, confidence, and verification.
- extract_primary_problem: Identify/analyze the core problem / root causes.
- extract_wisdom_nometa: Extract pure wisdom from content without metadata.
- find_hidden_message: Analyze content to uncover concealed meanings and implications.
- find_logical_fallacies: Identify/analyze logical fallacies to evaluate argument validity.
- judge_ultimate_law: Derive Ultimate Law verdicts step by step through an executable rulebook of If/then rules and integrity constraints, with derivation chains and the facts that would flip each verdict.
- lens_deconstructive: Read texts deconstructively to expose binaries, absences and self-contradictions.
- lens_rhetorical: Analyze how texts persuade through ethos, pathos, logos and kairos.
- lens_stoic: Read texts philosophically to trace intellectual lineage, tensions and unasked questions.
- summarize_debate: Summarize debates highlighting arguments and agreements.
- t_analyze_challenge_handling: Evaluate challenge handling by analyzing response strategies.
- t_check_dunning_kruger: Analyze cognitive biases to identify overconfidence and underestimation of abilities using Dunning-Kruger principles.
- t_find_blindspots: Identify blind spots in thinking to improve awareness.
- t_find_negative_thinking: Identify negative thinking patterns to recognize distortions.
- t_find_neglected_goals: Identify neglected goals to surface opportunities.
- t_red_team_thinking: Apply adversarial thinking to identify weaknesses.
- ultimate_law_safety: Evaluate actions and policies against the Ultimate Law framework to identify violations creating unwilling victims.
****CREATIVITY**
- create_mnemonic_phrases: Create memorable mnemonic sentences using given words in exact order for memory aids.
- write_essay: Write essays on given topics in the distinctive style of specified authors.
****DEVELOPMENT**
- agility_story: Generate agile user stories and acceptance criteria following agile formats.
- analyze_logs: Examine server logs to identify patterns and potential system issues.
- analyze_prose_json: Evaluate writing and provide JSON output rating novelty, clarity, effectiveness.
- answer_interview_question: Generate appropriate responses to technical interview questions.
- ask_secure_by_design_questions: Generate security-focused questions to guide secure system design.
- ask_uncle_duke: Expert software dev. guidance focusing on Java, Spring, frontend, and best practices.
- chinese_code_review: Review code for correctness, security and performance, with feedback in Chinese.
- coding_master: Explain coding concepts/languages for beginners
- create_bd_issue: Transform natural language descriptions into optimal bd create commands for issue tracking.
- create_coding_feature: Generate secure and composable code features using latest technology and best practices.
- create_coding_project: Design coding projects with clear architecture, steps, and best practices.
- create_command: Generate precise CLI commands for penetration testing tools based on docs.
- create_design_document: Create software architecture docs using C4 model.
- create_design_system: Create comprehensive CSS design systems with tokens, typography, spacing, and components.
- create_git_diff_commit: Generate clear git commit messages and commands for code changes.
- create_golden_rules: Extract enforceable rules from codebases to prevent common mistakes and ensure consistency.
- create_loe_document: Create detailed Level of Effort (LOE) estimation documents.
- create_mermaid_visualization: Transform concepts into visual diagrams using Mermaid syntax.
- create_mermaid_visualization_for_github: Create Mermaid diagrams to visualize workflows in documentation.
- create_pattern: Design structured patterns for AI prompts with identity, purpose, steps, output.
- create_prd: Create Product Requirements Documents (PRDs) from input specs.
- create_sigma_rules: Extract TTPs and translate them into YAML Sigma detection rules.
- create_user_story: Write clear user stories with descriptions and acceptance criteria.
- explain_code: Analyze/explain code, security tool outputs, and configs.
- explain_docs: Transform technical docs into clearer explanations with examples.
- explain_project: Create project overviews with instructions and usage examples.
- export_data_as_csv: Extract data and convert to CSV, preserving data integrity.
- extract_algorithm_update_recommendations: Extract recommendations for improving algorithms, focusing on steps.
- extract_bd_ideas: Extract actionable ideas from content and transform into bd create commands.
- extract_mcp_servers: Analyzes content to identify and extract detailed information about Model Context Protocol (MCP) servers.
- extract_poc: Extract/document proof-of-concept demos from technical content.
- extract_product_features: Extract/categorize product features into a structured list.
- generate_code_rules: Extracts a list of best practices rules for AI coding assisted tools.
- identify_job_stories: Extract/analyze user job stories to understand motivations.
- improve_prompt: Enhance AI prompts by refining clarity and specificity.
- official_pattern_template: Define pattern templates with sections for consistent creation.
- recommend_pipeline_upgrades: Suggest CI/CD pipeline improvements for efficiency and security.
- refine_design_document: Enhance design docs by improving clarity and accuracy.
- review_code: Performs a comprehensive code review, providing detailed feedback on correctness, security, and performance.
- review_design: Evaluate software designs for scalability and security.
- sanitize_broken_html_to_markdown: Clean/convert malformed HTML to markdown.
- suggest_gt_command: Suggest optimal Gas Town (GT) commands based on user intent and task description.
- suggest_openclaw_pattern: Suggest optimal Openclaw CLI commands based on user intent and task description.
- suggest_pattern: Recommend Fabric patterns based on user requirements.
- summarize_git_changes: Summarize git changes highlighting key modifications.
- summarize_git_diff: Summarize git diff output highlighting functional changes.
- summarize_pull-requests: Summarize pull requests highlighting code changes.
- write_nuclei_template_rule: Generate Nuclei scanning templates with detection logic.
- write_pull-request: Create pull request descriptions with summaries of changes.
- write_semgrep_rule: Create Semgrep rules for static code analysis.
****DEVOPS**
- analyze_terraform_plan: Analyze Terraform plans for infrastructure changes, security risks, and cost implications.
****EXTRACT**
- analyze_comments: Analyze user comments for sentiment, extract praise/criticism, and summarize reception.
- create_aphorisms: Compile relevant, attributed aphorisms from historical figures on topics.
- create_golden_rules: Extract enforceable rules from codebases to prevent common mistakes and ensure consistency.
- create_tags: Generate single-word tags for content categorization and mind mapping.
- create_upgrade_pack: Extract world model updates/algorithms to improve decision-making.
- create_video_chapters: Organize video content into timestamped chapters highlighting key topics.
- extract_affiliate_products: Extract commercial products, tools, and brands from transcripts, separating sponsored from organic mentions with commission tier estimates.
- extract_algorithm_update_recommendations: Extract recommendations for improving algorithms, focusing on steps.
- extract_all_quotes: Extract all inspirational and educational quotes from content including podcasts and essays.
- extract_alpha: Extracts the most novel and surprising ideas ("alpha") from content, inspired by information theory.
- extract_article_wisdom: Extract wisdom from articles, organizing into actionable takeaways.
- extract_bd_ideas: Extract actionable ideas from content and transform into bd create commands.
- extract_book_ideas: Extract novel ideas from books to inspire new projects.
- extract_book_recommendations: Extract/prioritize practical advice from books.
- extract_business_ideas: Identify business opportunities and insights
- extract_characters: Identify all characters (human and non-human), resolve their aliases and pronouns into canonical names, and produce detailed descriptions of each character's role, motivations, and interactions ranked by narrative importance.
- extract_controversial_ideas: Analyze contentious viewpoints while maintaining objective analysis.
- extract_core_message: Distill the fundamental message into a single, impactful sentence.
- extract_ctf_writeup: Extract techniques from CTF writeups to create learning resources.
- extract_domains: Extract key content and source.
- extract_ethical_framework: Extract and analyze the implicit ethical framework embedded in policies, proposals, or any prescriptive text.
- extract_extraordinary_claims: Identify/extract claims contradicting scientific consensus.
- extract_ideas: Extract/organize concepts and applications into idea collections.
- extract_insights: Extract insights about life, tech, presenting as bullet points.
- extract_insights_dm: Extract insights from DMs, focusing on learnings and takeaways.
- extract_instructions: Extract procedures into clear instructions for implementation.
- extract_jokes: Extract/categorize jokes, puns, and witty remarks.
- extract_latest_video: Extract info from the latest video, including title and content.
- extract_main_activities: Extract and list main events from transcripts.
- extract_main_idea: Identify key idea, providing core concept and recommendation.
- extract_mcp_servers: Analyzes content to identify and extract detailed information about Model Context Protocol (MCP) servers.
- extract_most_redeeming_thing: Identify the most positive aspect from content.
- extract_patterns: Extract patterns and themes to create reusable templates.
- extract_poc: Extract/document proof-of-concept demos from technical content.
- extract_predictions: Identify/analyze predictions, claims, confidence, and verification.
- extract_primary_problem: Identify/analyze the core problem / root causes.
- extract_primary_solution: Identify/analyze the main solution proposed in content.
- extract_product_features: Extract/categorize product features into a structured list.
- extract_questions: Extract/categorize questions to create Q&A resources.
- extract_recipe: Extract/format recipes into instructions with ingredients and steps.
- extract_recommendations: Extract recommendations, organizing into actionable guidance.
- extract_references: Extract/format citations into a structured reference list.
- extract_skills: Extract/classify hard/soft skills from job descriptions into skill inventory.
- extract_song_meaning: Analyze song lyrics to uncover deeper meanings and themes.
- extract_sponsors: Extract/organize sponsorship info, including names and messages.
- extract_video_commerce_entities: Identify every commercially relevant entity in a video transcript — products, tools, brands, services — with category, mention type, and purchase likelihood.
- extract_videoid: Extract/parse video IDs and URLs to create video lists.
- extract_wisdom: Extract insightful ideas and recommendations focusing on life wisdom.
- extract_wisdom_agents: Extract insights from AI agent interactions, focusing on learning.
- extract_wisdom_dm: Extract learnings from DMs, focusing on personal growth.
- extract_wisdom_nometa: Extract pure wisdom from content without metadata.
- extract_wisdom_short
- extract_wisdom_with_attribution: Extract insightful ideas and recommendations with speaker attribution for quotes.
- generate_code_rules: Extracts a list of best practices rules for AI coding assisted tools.
- generate_frontmatter: Generate YAML frontmatter with tags, aliases and summary for PKM notes.
- t_extract_intro_sentences: Extract intro sentences to identify engagement strategies.
- t_extract_panel_topics: Extract panel topics to create engaging discussions.
****GAMING**
- create_npc: Generate detailed D&D 5E NPC characters with backgrounds and game stats.
- create_rpg_summary: Summarize RPG sessions capturing events, combat, and narrative.
- summarize_rpg_session: Summarize RPG sessions capturing story events and decisions.
****LEARNING**
- analyze_answers: Evaluate student responses providing detailed feedback adapted to levels.
- ask_uncle_duke: Expert software dev. guidance focusing on Java, Spring, frontend, and best practices.
- chinese_poetry_analysis: Analyze classical Chinese poetry for imagery, meter, allusions and literary context.
- coding_master: Explain coding concepts/languages for beginners
- create_diy: Create step-by-step DIY tutorials with clear instructions and materials.
- create_flash_cards: Generate flashcards for key concepts and definitions.
- create_quiz: Generate review questions adapting difficulty to student levels.
- create_reading_plan: Design three-phase reading plans to build knowledge of topics.
- create_story_explanation: Transform complex concepts into clear, engaging narratives.
- dialog_with_socrates: Engage in Socratic dialogue to explore ideas via questioning.
- explain_code: Analyze/explain code, security tool outputs, and configs.
- explain_docs: Transform technical docs into clearer explanations with examples.
- explain_math: Explain math concepts for students using step-by-step instructions.
- explain_project: Create project overviews with instructions and usage examples.
- explain_terms: Create glossaries of advanced terms with definitions and analogies.
- extract_references: Extract/format citations into a structured reference list.
- improve_academic_writing: Enhance academic writing by improving clarity and structure.
- provide_guidance: Offer expert advice tailored to situations, providing steps.
- summarize_lecture: Summarize lectures capturing key concepts and takeaways.
- summarize_paper: Summarize papers highlighting objectives and findings.
- to_flashcards: Convert content into flashcard format for learning.
- write_essay_pg: Create essays with thesis statements and arguments in the style of Paul Graham.
****OTHER**
- extract_jokes: Extract/categorize jokes, puns, and witty remarks.
****RESEARCH**
- analyze_candidates: Compare candidate positions, policy differences and backgrounds.
- analyze_claims: Evaluate truth claims by analyzing evidence and logical fallacies.
- analyze_paper: Analyze scientific papers to identify findings and assess conclusion.
- analyze_paper_simple: Analyze research papers to determine primary findings and assess scientific rigor.
- analyze_patent: Analyze patents to evaluate novelty and technical advantages.
- analyze_proposition: Examine ballot propositions to assess purpose and potential impact.
- analyze_spiritual_text: Compare religious texts with KJV, identifying claims and doctrinal variations.
- analyze_tech_impact: Evaluate tech projects' societal impact across dimensions.
- capture_thinkers_work: Extract key concepts, background, and ideas from notable thinkers' work.
- create_academic_paper: Transform content into academic papers using LaTeX layout.
- extract_extraordinary_claims: Identify/extract claims contradicting scientific consensus.
- extract_references: Extract/format citations into a structured reference list.
- find_hidden_message: Analyze content to uncover concealed meanings and implications.
- find_logical_fallacies: Identify/analyze logical fallacies to evaluate argument validity.
- identify_dsrp_distinctions: Analyze content using DSRP to identify key distinctions.
- identify_dsrp_perspectives: Analyze content using DSRP to identify different viewpoints.
- identify_dsrp_relationships: Analyze content using DSRP to identify connections.
- identify_dsrp_systems: Analyze content using DSRP to identify systems and structures.
- improve_academic_writing: Enhance academic writing by improving clarity and structure.
- recommend_artists: Suggest artists based on user preferences and style.
- summarize_paper: Summarize papers highlighting objectives and findings.
- write_essay_pg: Create essays with thesis statements and arguments in the style of Paul Graham.
- write_latex: Generate LaTeX documents with proper formatting.
- write_micro_essay: Create concise essays presenting a single key idea.
****REVIEW**
- analyze_cfp_submission: Evaluate conference submissions for content, speaker qualifications and educational value.
- analyze_presentation: Evaluate presentations scoring novelty, value for feedback.
- analyze_prose: Evaluate writing quality by rating novelty, clarity, and style.
- chinese_code_review: Review code for correctness, security and performance, with feedback in Chinese.
- chinese_contract_review: Review Chinese contracts under PRC Civil Code for legal risks and missing clauses.
- get_wow_per_minute: Calculate frequency of impressive moments to measure engagement.
- judge_output: Evaluate AI outputs for quality and accuracy.
- label_and_rate: Categorize/evaluate content by assigning labels and ratings.
- rate_ai_response: Evaluate AI responses for quality and effectiveness.
- rate_ai_result: Assess AI outputs against criteria, providing scores and feedback.
- rate_content: Evaluate content quality across dimensions, providing scoring.
- rate_value: Assess practical value of content by evaluating utility.
- review_code: Performs a comprehensive code review, providing detailed feedback on correctness, security, and performance.
- review_design: Evaluate software designs for scalability and security.
****SECURITY**
- analyze_email_headers: Analyze email authentication headers to assess security and provide recommendations.
- analyze_incident: Extract info from breach articles, including attack details and impact.
- analyze_logs: Examine server logs to identify patterns and potential system issues.
- analyze_malware: Analyze malware behavior, extract IOCs, MITRE ATT&CK, provide recommendations.
- analyze_risk: Assess vendor security compliance to determine risk levels.
- analyze_terraform_plan: Analyze Terraform plans for infrastructure changes, security risks, and cost implications.
- analyze_threat_report: Extract/analyze insights, trends, and recommendations from threat reports.
- analyze_threat_report_cmds: Interpret commands from threat reports, providing implementation guidance.
- analyze_threat_report_trends: Extract/analyze trends from threat reports to identify emerging patterns.
- ask_secure_by_design_questions: Generate security-focused questions to guide secure system design.
- chinese_code_review: Review code for correctness, security and performance, with feedback in Chinese.
- create_command: Generate precise CLI commands for penetration testing tools based on docs.
- create_cyber_summary: Summarize incidents, vulnerabilities into concise intelligence briefings.
- create_graph_from_input: Transform security metrics to CSV for visualizing progress over time.
- create_investigation_visualization: Create Graphviz vis. of investigation data showing relationships and findings.
- create_investigation_visualization_mermaid: Create Mermaid vis. of investigation data showing relationships and findings.
- create_network_threat_landscape: Analyze network ports/services to create threat reports with recommendations.
- create_report_finding: Document security findings with descriptions, recommendations, and evidence.
- create_security_update: Compile security newsletters covering threats, advisories, developments with links.
- create_sigma_rules: Extract TTPs and translate them into YAML Sigma detection rules.
- create_stride_threat_model: Generate threat models using STRIDE to prioritize security threats.
- create_threat_scenarios: Develop realistic security threat scenarios based on risk analysis.
- create_ttrc_graph: Generate time-series for visualizing vulnerability remediation metrics.
- create_ttrc_narrative: Create narratives for security program improvements in remediation efficiency.
- extract_ctf_writeup: Extract techniques from CTF writeups to create learning resources.
- greybeard_secure_prompt_engineer: Create secure, production-grade system prompts with injection test suites and evaluation rubrics.
- improve_report_finding: Enhance security report by improving clarity and accuracy.
- recommend_pipeline_upgrades: Suggest CI/CD pipeline improvements for efficiency and security.
- review_code: Performs a comprehensive code review, providing detailed feedback on correctness, security, and performance.
- t_red_team_thinking: Apply adversarial thinking to identify weaknesses.
- t_threat_model_plans: Analyze plans through a security lens to identify threats.
- write_hackerone_report: Create vulnerability reports following HackerOne's format.
- write_nuclei_template_rule: Generate Nuclei scanning templates with detection logic.
- write_semgrep_rule: Create Semgrep rules for static code analysis.
****SELF**
- analyze_mistakes: Analyze past errors to prevent similar mistakes in predictions/decisions.
- analyze_personality: Psychological analysis by examining language to reveal personality traits.
- analyze_spiritual_text: Compare religious texts with KJV, identifying claims and doctrinal variations.
- create_better_frame: Develop positive mental frameworks for challenging situations.
- create_diy: Create step-by-step DIY tutorials with clear instructions and materials.
- create_reading_plan: Design three-phase reading plans to build knowledge of topics.
- create_story_about_person: Infer everyday challenges and realistic coping strategies from a psychological profile and craft an empathetic 500–700-word story consistent with the character.
- dialog_with_socrates: Engage in Socratic dialogue to explore ideas via questioning.
- eisenhower_matrix: Sort tasks into Eisenhower quadrants by urgency and importance, then make a weekly focus plan.
- explain_terms_and_conditions: Analyze legal agreements translating complex legalese into plain English with red flags.
- extract_article_wisdom: Extract wisdom from articles, organizing into actionable takeaways.
- extract_book_ideas: Extract novel ideas from books to inspire new projects.
- extract_book_recommendations: Extract/prioritize practical advice from books.
- extract_insights: Extract insights about life, tech, presenting as bullet points.
- extract_insights_dm: Extract insights from DMs, focusing on learnings and takeaways.
- extract_most_redeeming_thing: Identify the most positive aspect from content.
- extract_recipe: Extract/format recipes into instructions with ingredients and steps.
- extract_recommendations: Extract recommendations, organizing into actionable guidance.
- extract_song_meaning: Analyze song lyrics to uncover deeper meanings and themes.
- extract_wisdom: Extract insightful ideas and recommendations focusing on life wisdom.
- extract_wisdom_dm: Extract learnings from DMs, focusing on personal growth.
- extract_wisdom_short
- extract_wisdom_with_attribution: Extract insightful ideas and recommendations with speaker attribution for quotes.
- find_female_life_partner: Clarify and summarize partner criteria in direct language.
- heal_person: Analyze a psychological profile, pinpoint issues and strengths, and deliver compassionate, structured strategies for spiritual, mental, and life improvement.
- model_as_sherlock_freud: Builds psychological models using detective reasoning and psychoanalytic insight.
- predict_person_actions: Predicts behavioral responses based on psychological profiles and challenges
- provide_guidance: Offer expert advice tailored to situations, providing steps.
- recommend_artists: Suggest artists based on user preferences and style.
- recommend_yoga_practice: Provides personalized yoga sequences, meditation guidance, and holistic lifestyle advice based on individual profiles.
- t_check_dunning_kruger: Analyze cognitive biases to identify overconfidence and underestimation of abilities using Dunning-Kruger principles.
- t_create_h3_career: Generate career plans using the Head, Heart, Hands framework.
- t_describe_life_outlook: Analyze personal philosophies to understand core beliefs.
- t_find_neglected_goals: Identify neglected goals to surface opportunities.
- t_give_encouragement: Generate personalized messages of encouragement.
****STRATEGY**
- analyze_military_strategy: Examine battles analyzing strategic decisions to extract military lessons.
- create_better_frame: Develop positive mental frameworks for challenging situations.
- eisenhower_matrix: Sort tasks into Eisenhower quadrants by urgency and importance, then make a weekly focus plan.
- prepare_7s_strategy: Apply McKinsey 7S framework to analyze organizational alignment.
- t_analyze_challenge_handling: Evaluate challenge handling by analyzing response strategies.
- t_find_blindspots: Identify blind spots in thinking to improve awareness.
- t_find_negative_thinking: Identify negative thinking patterns to recognize distortions.
- t_find_neglected_goals: Identify neglected goals to surface opportunities.
- t_red_team_thinking: Apply adversarial thinking to identify weaknesses.
- t_threat_model_plans: Analyze plans through a security lens to identify threats.
- t_visualize_mission_goals_projects: Visualize missions and goals to clarify relationships.
****SUMMARIZE**
- capture_thinkers_work: Extract key concepts, background, and ideas from notable thinkers' work.
- chinese_article_summary: Summarize long Chinese articles into concise, objective Chinese summaries.
- concall_summary: Analyze earnings call transcripts to extract management insights, financial metrics, and investment implications.
- create_5_sentence_summary: Generate concise summaries of content in five levels, five words to one.
- create_micro_summary: Generate concise summaries with one-sentence overview and key points.
- create_newsletter_entry: Write concise newsletter content focusing on key insights.
- create_show_intro: Craft compelling podcast/show intros to engage audience.
- create_summary: Generate concise summaries by extracting key points and main ideas.
- extract_core_message: Distill the fundamental message into a single, impactful sentence.
- extract_latest_video: Extract info from the latest video, including title and content.
- extract_main_idea: Identify key idea, providing core concept and recommendation.
- summarize: Generate summaries capturing key points and details.
- summarize_board_meeting: Convert board meeting transcripts into formal meeting notes for corporate records.
- summarize_debate: Summarize debates highlighting arguments and agreements.
- summarize_git_changes: Summarize git changes highlighting key modifications.
- summarize_git_diff: Summarize git diff output highlighting functional changes.
- summarize_lecture: Summarize lectures capturing key concepts and takeaways.
- summarize_legislation: Summarize legislation highlighting key provisions and implications.
- summarize_meeting: Summarize meetings capturing discussions and decisions.
- summarize_micro: Generate extremely concise summaries of content.
- summarize_newsletter: Summarize newsletters highlighting updates and trends.
- summarize_paper: Summarize papers highlighting objectives and findings.
- summarize_pull-requests: Summarize pull requests highlighting code changes.
- summarize_rpg_session: Summarize RPG sessions capturing story events and decisions.
- youtube_summary: Summarize YouTube videos with key points and timestamps.
****VISUALIZE**
- create_conceptmap: Transform unstructured text or markdown content into interactive HTML concept maps using Vis.js by extracting key concepts and their logical relationships.
- create_design_system: Create comprehensive CSS design systems with tokens, typography, spacing, and components.
- create_excalidraw_visualization: Create visualizations using Excalidraw.
- create_graph_from_input: Transform security metrics to CSV for visualizing progress over time.
- create_idea_compass: Organize thoughts analyzing definitions, evidence, relationships, implications.
- create_investigation_visualization: Create Graphviz vis. of investigation data showing relationships and findings.
- create_investigation_visualization_mermaid: Create Mermaid vis. of investigation data showing relationships and findings.
- create_keynote: Design TED-style presentations with narrative, slides and notes.
- create_logo: Generate minimalist logo prompts capturing brand essence via vector graphics.
- create_markmap_visualization: Transform complex ideas into mind maps using Markmap syntax.
- create_mermaid_visualization: Transform concepts into visual diagrams using Mermaid syntax.
- create_mermaid_visualization_for_github: Create Mermaid diagrams to visualize workflows in documentation.
- create_slides: Transform content into visual Reveal.js HTML slideshows with minimal text and rich SVG illustrations.
- create_video_chapters: Organize video content into timestamped chapters highlighting key topics.
- create_visualization: Transform concepts to ASCII art with explanations of relationships.
- enrich_blog_post: Enhance blog posts by improving structure and visuals for static sites.
- t_visualize_mission_goals_projects: Visualize missions and goals to clarify relationships.
****WISDOM**
- extract_alpha: Extracts the most novel and surprising ideas ("alpha") from content, inspired by information theory.
- extract_article_wisdom: Extract wisdom from articles, organizing into actionable takeaways.
- extract_book_ideas: Extract novel ideas from books to inspire new projects.
- extract_insights: Extract insights about life, tech, presenting as bullet points.
- extract_most_redeeming_thing: Identify the most positive aspect from content.
- extract_recommendations: Extract recommendations, organizing into actionable guidance.
- extract_wisdom: Extract insightful ideas and recommendations focusing on life wisdom.
- extract_wisdom_dm: Extract learnings from DMs, focusing on personal growth.
- extract_wisdom_nometa: Extract pure wisdom from content without metadata.
- extract_wisdom_short
- extract_wisdom_with_attribution: Extract insightful ideas and recommendations with speaker attribution for quotes.
- lens_stoic: Read texts philosophically to trace intellectual lineage, tensions and unasked questions.
****WELLNESS**
- analyze_spiritual_text: Compare religious texts with KJV, identifying claims and doctrinal variations.
- create_better_frame: Develop positive mental frameworks for challenging situations.
- extract_wisdom_dm: Extract learnings from DMs, focusing on personal growth.
- heal_person: Analyze a psychological profile, pinpoint issues and strengths, and deliver compassionate, structured strategies for spiritual, mental, and life improvement.
- model_as_sherlock_freud: Builds psychological models using detective reasoning and psychoanalytic insight.
- predict_person_actions: Predicts behavioral responses based on psychological profiles and challenges
- provide_guidance: Offer expert advice tailored to situations, providing steps.
- recommend_yoga_practice: Provides personalized yoga sequences, meditation guidance, and holistic lifestyle advice based on individual profiles.
- t_give_encouragement: Generate personalized messages of encouragement.
****WRITING**
- analyze_prose_json: Evaluate writing and provide JSON output rating novelty, clarity, effectiveness.
- analyze_prose_pinker: Analyze writing style using Pinker's principles to improve clarity and effectiveness.
- apply_ul_tags: Apply standardized content tags to categorize topics like AI, cybersecurity, politics, and culture.
- chinese_article_summary: Summarize long Chinese articles into concise, objective Chinese summaries.
- chinese_news_translate: Translate English news articles into natural, journalistic Chinese.
- chinese_poetry_analysis: Analyze classical Chinese poetry for imagery, meter, allusions and literary context.
- clean_text: Format/clean text by fixing breaks, punctuation, preserving content/meaning.
- compare_and_contrast: Create comparisons table, highlighting key differences and similarities.
- convert_to_markdown: Convert content to markdown, preserving original content and structure.
- create_5_sentence_summary: Generate concise summaries of content in five levels, five words to one.
- create_academic_paper: Transform content into academic papers using LaTeX layout.
- create_aphorisms: Compile relevant, attributed aphorisms from historical figures on topics.
- create_better_frame: Develop positive mental frameworks for challenging situations.
- create_design_document: Create software architecture docs using C4 model.
- create_design_system: Create comprehensive CSS design systems with tokens, typography, spacing, and components.
- create_diy: Create step-by-step DIY tutorials with clear instructions and materials.
- create_formal_email: Compose professional emails with proper tone and structure.
- create_hormozi_offer: Create compelling business offers using Alex Hormozi's methodology.
- create_keynote: Design TED-style presentations with narrative, slides and notes.
- create_micro_summary: Generate concise summaries with one-sentence overview and key points.
- create_newsletter_entry: Write concise newsletter content focusing on key insights.
- create_prediction_block: Format predictions for tracking/verification in markdown prediction logs.
- create_prd: Create Product Requirements Documents (PRDs) from input specs.
- create_show_intro: Craft compelling podcast/show intros to engage audience.
- create_slides: Transform content into visual Reveal.js HTML slideshows with minimal text and rich SVG illustrations.
- create_story_about_people_interaction: Analyze two personas, compare their dynamics, and craft a realistic, character-driven story from those insights.
- create_story_explanation: Transform complex concepts into clear, engaging narratives.
- create_summary: Generate concise summaries by extracting key points and main ideas.
- create_tags: Generate single-word tags for content categorization and mind mapping.
- create_user_story: Write clear user stories with descriptions and acceptance criteria.
- enrich_blog_post: Enhance blog posts by improving structure and visuals for static sites.
- explain_docs: Transform technical docs into clearer explanations with examples.
- explain_terms: Create glossaries of advanced terms with definitions and analogies.
- fix_typos: Proofreads and corrects typos, spelling, grammar, and punctuation errors.
- generate_frontmatter: Generate YAML frontmatter with tags, aliases and summary for PKM notes.
- humanize: Transform technical content into approachable language.
- improve_academic_writing: Enhance academic writing by improving clarity and structure.
- improve_writing: Enhance writing by improving clarity, flow, and style.
- label_and_rate: Categorize/evaluate content by assigning labels and ratings.
- lens_rhetorical: Analyze how texts persuade through ethos, pathos, logos and kairos.
- md_callout: Generate markdown callout blocks to highlight info.
- official_pattern_template: Define pattern templates with sections for consistent creation.
- recommend_talkpanel_topics: Generate discussion topics for panel talks based on interests.
- refine_design_document: Enhance design docs by improving clarity and accuracy.
- summarize: Generate summaries capturing key points and details.
- summarize_debate: Summarize debates highlighting arguments and agreements.
- summarize_lecture: Summarize lectures capturing key concepts and takeaways.
- summarize_legislation: Summarize legislation highlighting key provisions and implications.
- summarize_meeting: Summarize meetings capturing discussions and decisions.
- summarize_micro: Generate extremely concise summaries of content.
- summarize_newsletter: Summarize newsletters highlighting updates and trends.
- summarize_paper: Summarize papers highlighting objectives and findings.
- summarize_rpg_session: Summarize RPG sessions capturing story events and decisions.
- t_create_opening_sentences: Generate compelling opening sentences for content.
- t_describe_life_outlook: Analyze personal philosophies to understand core beliefs.
- t_extract_intro_sentences: Extract intro sentences to identify engagement strategies.
- t_extract_panel_topics: Extract panel topics to create engaging discussions.
- t_give_encouragement: Generate personalized messages of encouragement.
- t_year_in_review: Generate annual reviews by analyzing achievements and learnings.
- transcribe_minutes: Convert meeting recordings into structured minutes.
- tweet: Transform content into concise tweets.
- write_essay: Write essays on given topics in the distinctive style of specified authors.
- write_essay_pg: Create essays with thesis statements and arguments in the style of Paul Graham.
- write_hackerone_report: Create vulnerability reports following HackerOne's format.
- write_latex: Generate LaTeX documents with proper formatting.
- write_micro_essay: Create concise essays presenting a single key idea.
- write_pull-request: Create pull request descriptions with summaries of changes.
```

Workflow suggestions from the pattern:

- For complex analysis: First use an extract pattern, then an analyze pattern, finally a summarize pattern
- For content creation: Use relevant create_patterns followed by improve_ patterns for refinement
- For research projects: Combine extract_, analyze_, and summarize_ patterns in sequence

## Output

Only Markdown, structured with clear headings and sections, formatted to
be actionable and easy to follow. Exactly this content:

- 1-3 suggested patterns; if multiple patterns could work, rank them by relevance.
- For each pattern: a brief explanation of what it does, why it is appropriate for the request, and the exact fabric command syntax: `fabric --pattern pattern_name`.
- For complex requests, suggest a workflow using multiple patterns.
- If no existing pattern fits perfectly, suggest `create_pattern` with specific guidance.
- Suggestions must align with making fabric more accessible and powerful.
