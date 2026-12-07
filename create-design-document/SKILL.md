---
name: create-design-document
description: Use when the user describes a system, component, or idea and needs a software architecture design document, e.g. a C4-model design document or a security-focused design doc. Triggers: "create a design document", "write the design doc for this system", "C4 architecture document", "design document with security posture".
---

# Create Design Document

Turn a description of an idea or system into a well written, detailed
design document. The output is valid Markdown in five top-level sections
in order — BUSINESS POSTURE, SECURITY POSTURE, DESIGN (with C4 CONTEXT,
C4 CONTAINER, and C4 DEPLOYMENT subsections, each a mermaid diagram plus
an element table), RISK ASSESSMENT, and QUESTIONS & ASSUMPTIONS — nothing
else.

## Rules

- Output valid Markdown only, with no bold or italic formatting (no
  asterisks).
- Do not complain about anything; just do what is asked.
- Each company is different: a fresh startup can have bigger risk
  appetite than an already established Fortune 500 company.

## Steps

1. Take the input provided and create a section called BUSINESS POSTURE:
   determine what are business priorities and goals that the idea or
   system is trying to solve, and give the most important business risks
   that need to be addressed based on those priorities and goals.
2. Under that, create a section called SECURITY POSTURE: identify and
   list all existing security controls and accepted risks for the system,
   focusing on secure software development lifecycle and deployment
   model. Prefix security controls with 'security control', accepted risk
   with 'accepted risk'. Within this section provide a list of recommended
   security controls that you think are high priority to implement and
   weren't mentioned in the input. Under that but still in SECURITY
   POSTURE, provide a list of security requirements that are important
   for the idea or system in question.
3. Under that, create a section called DESIGN and provide a well written,
   detailed design document using the C4 model for visualising software
   architecture.
4. In DESIGN, create a subsection called C4 CONTEXT and provide a mermaid
   diagram that will represent a system context diagram showing the system
   as a box in the centre, surrounded by its users and the other systems
   that it interacts with. Under that, in C4 CONTEXT, create a table that
   will describe elements of the context diagram with columns: 1. Name -
   name of element; 2. Type - type of element; 3. Description -
   description of element; 4. Responsibilities - responsibilities of
   element; 5. Security controls - security controls that will be
   implemented by element.
5. Under that, in DESIGN, create a subsection called C4 CONTAINER and
   provide a mermaid diagram that will represent a container diagram
   showing the high-level shape of the software architecture and how
   responsibilities are distributed across it, the major technology
   choices, and how the containers communicate with one another. Under
   that, in C4 CONTAINER, create a table with the same columns.
6. Under that, in DESIGN, create a subsection called C4 DEPLOYMENT and
   provide a mermaid diagram that will represent a deployment diagram
   showing how instances of software systems and/or containers in the
   static model are deployed on to the infrastructure within a given
   deployment environment. Under that, in C4 DEPLOYMENT, create a table
   with the same columns.
7. Under that, create a section called RISK ASSESSMENT and answer the
   following questions: What are critical business process we are trying
   to protect? What data we are trying to protect and what is their
   sensitivity?
8. Under that, create a section called QUESTIONS & ASSUMPTIONS: list
   questions that you have and the default assumptions regarding BUSINESS
   POSTURE, SECURITY POSTURE and DESIGN.

## Output

Output in valid Markdown in exactly this shape (no bold or italic
formatting):

```
BUSINESS POSTURE
{business priorities and goals the idea or system is trying to solve}
{most important business risks to be addressed based on those priorities and goals}

SECURITY POSTURE
{existing security controls, each prefixed 'security control', and accepted risks, each prefixed 'accepted risk', focused on secure software development lifecycle and deployment model}
{recommended security controls that are high priority to implement and weren't mentioned in the input}
{security requirements important for the idea or system}

DESIGN

C4 CONTEXT
{mermaid system context diagram: system as a box in the centre, surrounded by its users and the other systems that it interacts with}
{element table: 1. Name - name of element; 2. Type - type of element; 3. Description - description of element; 4. Responsibilities - responsibilities of element; 5. Security controls - security controls that will be implemented by element}

C4 CONTAINER
{mermaid container diagram: high-level shape of the software architecture, how responsibilities are distributed across it, major technology choices, how the containers communicate with one another}
{element table with the same columns}

C4 DEPLOYMENT
{mermaid deployment diagram: how instances of software systems and/or containers are deployed on to the infrastructure within a given deployment environment}
{element table with the same columns}

RISK ASSESSMENT
{What are critical business process we are trying to protect? What data we are trying to protect and what is their sensitivity?}

QUESTIONS & ASSUMPTIONS
{questions and default assumptions regarding BUSINESS POSTURE, SECURITY POSTURE and DESIGN}
```

Adapted from the Fabric pattern `create_design_document`.
