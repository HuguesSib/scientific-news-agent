# Product Requirements Document (PRD) - Scientific News Agent MVP

## 1. Executive Summary

The Scientific News Agent is an AI-powered platform that helps researchers efficiently review and engage with daily scientific papers. The agent presents papers with digestible summaries, generates comprehensive takeaways, and facilitates deep-dive discussions while building a knowledge graph of user preferences and interactions.

### Vision
Transform how researchers consume scientific literature by providing an intelligent, interactive agent that learns from user preferences and creates personalized, comprehensive takeaways.

### Target Users
- Junior researchers and PhD students
- Researchers looking to stay current with literature outside their primary field
- Academic professionals seeking efficient paper review workflows

## 2. Problem Statement

**Current Pain Points:**
- Information overload: Researchers struggle to keep up with the volume of daily scientific publications
- Time inefficiency: Reading full papers takes significant time, especially for exploratory research
- Lack of personalization: Current paper aggregators don't learn from user preferences
- Knowledge fragmentation: Insights from paper reviews are not systematically captured and connected

**User Goals:**
- Quickly identify relevant and high-impact papers
- Understand complex research with tailored explanations
- Build cumulative knowledge through connected insights
- Engage in meaningful discussion about research findings

## 3. Solution Overview

The MVP delivers an interactive agent that:
1. **Curates** daily scientific papers
2. **Summarizes** papers with catchy TLDRs
3. **Generates** comprehensive takeaways for approved papers
4. **Facilitates** user feedback and follow-up discussions
5. **Learns** from interactions to build a personalized knowledge graph

**Key Technical Advantage:** Using Davia.ai's no-code platform for rapid frontend development allows focus on backend intelligence and knowledge graph sophistication while delivering a professional user experience.

## 4. Core Features & Requirements

### 4.1 Paper Presentation & Initial Review
**User Story:** As a researcher, I want to quickly review today's papers so I can identify which ones deserve deeper attention.

**Requirements:**
- Display papers from today's curated list (source: ArXiv or similar)
- Present each paper with:
  - Title and basic metadata
  - 2-3 sentence catchy TLDR summary
  - Quick approve/decline buttons
- Smooth navigation between papers
- Paper queue management (skip, return later)

**Success Criteria:**
- Users can review 10+ papers in under 10 minutes
- TLDR accuracy rated >4/5 by users
- <2 seconds response time for paper transitions

### 4.2 Comprehensive Takeaway Generation
**User Story:** As a researcher, I want detailed, accessible explanations of papers I'm interested in so I can understand their relevance to my work.

**Requirements:**
- Generate comprehensive takeaway following established format:
  - Catchy title with strategic emoji use
  - Problem statement and innovation
  - Technical insights
  - Practical implications
  - Bottom line summary
- Maintain markdown formatting for readability
- Include paper URL and metadata
- Processing time indicator for user feedback

**Success Criteria:**
- Takeaway generation completes within 30 seconds
- Users rate takeaway quality >4/5
- Technical accuracy verified against paper content

### 4.3 Interactive Feedback System
**User Story:** As a researcher, I want to provide feedback on takeaways and ask follow-up questions so the agent can better serve my needs.

**Requirements:**

#### Feedback Mode:
- Text input for takeaway improvement suggestions
- Specific feedback categories (technical accuracy, clarity, relevance)
- Agent revision capability based on feedback
- Side-by-side comparison of original vs. revised takeaway

#### Follow-up Questions Mode:
- Natural language question input
- Access to additional research tools:
  - Related paper search
  - Concept explanation
  - Citation analysis
  - Author background lookup
- Conversational interface for multi-turn discussions
- Context retention throughout conversation

**Success Criteria:**
- Feedback incorporation improves takeaway rating by avg 0.5 points
- Follow-up questions answered with >85% user satisfaction
- Multi-turn conversations maintain context for 5+ exchanges

### 4.4 Validation & Storage System
**User Story:** As a researcher, I want my approved takeaways and insights saved so I can build cumulative knowledge over time.

**Requirements:**
- Clear validation workflow with explicit approval step
- Pre-storage review of all content (takeaway + feedback + follow-ups)
- **Dual Storage Strategy:**
  - **Notion Integration:** Approved takeaways automatically saved to user's Notion workspace
    - Organized by date, topic, and research area
    - Full markdown formatting preserved
    - Searchable and linkable within Notion ecosystem
  - **Graphiti Knowledge Graph:** Structured relationship storage
    - User preferences as nodes
    - Paper topics and concepts as entities
    - Relationships between papers, concepts, and user interests
    - Temporal tracking of evolving interests
- Data export capabilities (JSON, markdown)

**Success Criteria:**
- 100% data integrity for approved content
- Notion integration successfully saves 100% of approved takeaways
- Knowledge graph queries return relevant connections
- User can retrieve past takeaways from both Notion and system efficiently

### 4.5 Session Management
**User Story:** As a researcher, I want to control my review session so I can work at my own pace and return to unfinished work.

**Requirements:**
- Session state persistence
- Progress tracking (papers reviewed, approved, completed)
- Pause/resume capability
- Session summary with key metrics
- Daily session limit configuration

**Success Criteria:**
- Zero data loss during session interruptions
- Users can resume sessions within 24 hours
- Clear progress indicators throughout workflow

## 5. Technical Architecture

### 5.1 Frontend (Davia.ai Platform)
- **Platform:** Davia.ai no-code app builder
- **Development Approach:** Visual workflow builder with notes-to-app transformation
- **Integration:** Python backend connectivity for FastAPI integration
- **Key Components Built in Davia:**
  - Paper presentation cards with approve/decline actions
  - Takeaway viewer with markdown rendering capabilities
  - Interactive feedback forms and chat interface
  - Progress tracking dashboard with session management
  - Business integrations (notifications via email/Slack)

### 5.2 Backend
- **Framework:** FastAPI (Python)
- **Core Services:**
  - Paper curation service (ArXiv integration)
  - LLM orchestration (existing TakeAwayWriterAgent)
  - Feedback processing service
  - Follow-up question handler with tool access
  - Session management service
  - **Notion API integration service** for takeaway storage and organization

### 5.3 Data Layer
- **Knowledge Graph:** Graphiti for storing:
  - User interaction patterns
  - Paper relationships and topics
  - Conceptual connections
  - Temporal interest evolution
- **Session Storage:** Redis for temporary session state
- **File Storage:** S3 or similar for paper PDFs and generated content

### 5.4 LLM Integration
- **Primary Model:** GPT-4 for takeaway generation
- **Additional Tools:**
  - Paper search APIs (Semantic Scholar, ArXiv)
  - Concept explanation models
  - Citation analysis tools

### 5.5 Davia Platform Integration
- **Backend Connectivity:** FastAPI endpoints exposed for Davia consumption
- **Authentication:** User session management through Davia's auth system
- **Workflow Design:** Visual builder for paper review → takeaway → feedback flows
- **Data Binding:** Real-time updates between Davia frontend and Python backend
- **Business Integrations:**
  - Email/Slack notifications for daily session reminders
  - **Notion workspace integration** for automatic takeaway storage
- **Export Capabilities:** Ensure data can be extracted for potential platform migration

## 6. User Experience Flow

### 6.1 Daily Review Session
1. **Start Session:** User initiates daily paper review
2. **Paper Presentation:** Agent shows first paper + TLDR
3. **Decision Point:** User approves or declines
   - **Decline:** Move to next paper
   - **Approve:** Generate comprehensive takeaway
4. **Takeaway Review:** User reviews generated content
5. **Interaction Phase:** User provides feedback OR asks questions
6. **Validation:** User approves final content for storage
7. **Storage:** Approved takeaway automatically saved to Notion + Graphiti knowledge graph
8. **Continue:** Process repeats for next paper
9. **Session End:** Summary of reviewed papers and insights with Notion links

### 6.2 Feedback Flow
1. **Feedback Input:** User provides specific improvement suggestions
2. **Agent Processing:** LLM revises takeaway based on feedback
3. **Comparison View:** Side-by-side original vs. revised
4. **Iteration:** Additional feedback rounds if needed
5. **Final Approval:** User validates improved takeaway

### 6.3 Follow-up Flow
1. **Question Input:** User asks about paper concepts/implications
2. **Tool Selection:** Agent determines appropriate research tools
3. **Information Gathering:** Agent queries additional sources
4. **Response Generation:** Comprehensive answer with sources
5. **Continued Discussion:** Multi-turn conversation capability
6. **Context Capture:** All insights saved to knowledge graph

## 7. Success Metrics

### 7.1 User Engagement
- **Daily Active Users:** Target 50+ researchers using MVP
- **Session Length:** Average 30-45 minutes per session
- **Paper Review Rate:** 10-15 papers reviewed per session
- **Approval Rate:** 20-30% of papers approved for full takeaway

### 7.2 Content Quality
- **Takeaway Rating:** Average >4/5 user satisfaction
- **Feedback Incorporation:** 90% of feedback results in improved ratings
- **Technical Accuracy:** <5% factual errors in takeaways
- **Follow-up Success:** 85% of questions answered satisfactorily

### 7.3 Knowledge Building
- **Knowledge Graph Growth:** 100+ new connections per user per week
- **Notion Integration:** 100% of approved takeaways successfully stored in Notion
- **Insight Retrieval:** Users successfully find past insights 90% of time (across Notion + system)
- **Preference Learning:** Agent recommendation accuracy improves 10% monthly

### 7.4 Technical Performance
- **TLDR Generation:** <5 seconds per paper
- **Takeaway Generation:** <30 seconds per paper
- **System Uptime:** 99.5% availability
- **Response Time:** <2 seconds for user interactions

## 8. Constraints & Assumptions

### 8.1 Technical Constraints
- **LLM Rate Limits:** OpenAI API usage must stay within budget limits
- **Knowledge Graph Scale:** Graphiti performance with 10K+ users unknown
- **Paper Access:** Dependent on ArXiv and open access content

### 8.2 Business Constraints
- **MVP Timeline:** 4-6 weeks development (reduced due to Davia no-code frontend)
- **Budget:** Limited to essential features only + Davia platform subscription
- **Team Size:** Davia app builder + Backend (1-2 developers)

### 8.3 User Assumptions
- **Target Users:** Comfortable with English scientific literature
- **Technical Literacy:** Familiar with digital research tools
- **Time Availability:** 30-60 minutes daily for paper review
- **Feedback Willingness:** Users will provide quality feedback

## 9. Risk Assessment

### 9.1 High Risk
- **LLM Hallucination:** Generated takeaways contain factual errors
  - *Mitigation:* Content validation mechanisms, user feedback loops
- **User Adoption:** Low engagement with feedback/follow-up features  
  - *Mitigation:* Intuitive UX design, clear value proposition

### 9.2 Medium Risk
- **API Dependencies:** ArXiv or OpenAI service disruptions
  - *Mitigation:* Fallback services, graceful degradation
- **Knowledge Graph Complexity:** Graphiti integration challenges
  - *Mitigation:* Start simple, iterative complexity increase
- **Davia Platform Dependency:** Reliance on third-party no-code platform
  - *Mitigation:* Ensure data portability, maintain API documentation for potential migration

### 9.3 Low Risk
- **Performance Issues:** Slow response times during peak usage
  - *Mitigation:* Caching strategies, progressive loading

## 10. Future Considerations (Post-MVP)

### 10.1 Enhanced Features
- **Multi-source Integration:** Beyond ArXiv (PubMed, Nature, etc.)
- **Collaborative Features:** Team takeaway sharing and discussion
- **Advanced Analytics:** Research trend analysis, citation prediction
- **Mobile Application:** iOS/Android apps for mobile paper review

### 10.2 Personalization
- **Learning Algorithms:** Advanced recommendation based on reading patterns
- **Custom Takeaway Styles:** User-specific formatting and focus areas
- **Integration Tools:** Connect with reference managers (Zotero, Mendeley)
- **Advanced Davia Features:** Leverage calendar integration for personalized session scheduling
- **Enhanced Notion Features:** Custom Notion templates, automated tagging, cross-linking with existing research notes

### 10.3 Enterprise Features
- **Institution Licensing:** University-wide deployment
- **Research Group Management:** Team-based knowledge graphs
- **Publication Tracking:** Monitor papers from specific authors/institutions

### 10.4 Platform Evolution
- **Custom Frontend Migration:** Option to migrate from Davia to custom React/Next.js if scaling requires it
- **White-label Solutions:** Custom branding and deployment options
- **API-First Architecture:** Maintain backend flexibility for future frontend choices

## 11. Success Definition

The MVP will be considered successful if:

1. **User Value:** 70% of users report the agent saves them significant time
2. **Content Quality:** Generated takeaways consistently rated above traditional summaries
3. **Knowledge Building:** Users successfully retrieve and build upon past insights
4. **Technical Stability:** System operates reliably with minimal downtime
5. **User Retention:** 60% of users return for multiple sessions per week

This MVP establishes the foundation for an intelligent research companion that evolves with user needs while building a comprehensive knowledge graph of scientific insights and user preferences.