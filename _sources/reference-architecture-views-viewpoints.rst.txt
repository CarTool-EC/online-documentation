Reference Architecture Views & Viewpoints
=========================================

.. contents:: On this page
   :local:
   :depth: 1
   :class: eira-toc
   :backlinks: none

The European Interoperability Reference Architecture organises its building blocks and their relationships through four complementary architectural views, known as the LOST views: Legal, Organisational, Semantic, and Technical. These views provide a structured approach to addressing the multidimensional nature of interoperability in European public administrations, ensuring that digital services can effectively interact across organisational, jurisdictional, and technical boundaries.

Each view addresses a distinct aspect of interoperability challenges whilst maintaining coherence with the overall architecture. As a summary of what is later described: the Legal view encompasses regulatory requirements, governance frameworks, and compliance considerations that enable lawful cross-border data exchange. The Organisational view defines the business processes, roles, and collaborative arrangements necessary for coordinated service delivery. The Semantic view ensures shared understanding of information through standardised vocabularies, data models, and agreed meanings. The Technical view addresses the infrastructure, applications, and technical standards that enable system-to-system communication and data exchange.

This chapter also describes the viewpoints defined in EIRA. The difference between views and viewpoints is explained in :ref:`Views and viewpoints, differences and purposes <views-vs-viewpoints>`.

.. _lost-views:

Views
-----

As introduced, EIRA is composed of the four views defined in EIF (LOST): Legal, Organisational, Semantic and Technical. Each view represents a perspective focusing on a particular dimension of interoperability and encompasses the :doc:`building blocks <architecture-building-blocks-abbs>` relevant to that dimension.

.. grid:: 1 2 4 4
   :gutter: 2
   :class-container: eira-tiles

   .. grid-item-card:: Legal
      :class-card: eira-tile lost-l
      :shadow: none

      regulatory requirements, governance frameworks, and compliance considerations

   .. grid-item-card:: Organisational
      :class-card: eira-tile lost-o
      :shadow: none

      business processes, roles, and collaborative arrangements

   .. grid-item-card:: Semantic
      :class-card: eira-tile lost-s
      :shadow: none

      standardised vocabularies, data models, and agreed meanings

   .. grid-item-card:: Technical
      :class-card: eira-tile lost-t
      :shadow: none

      infrastructure, applications, and technical standards


.. _legal-view:

Legal view
~~~~~~~~~~

The **Legal view** addresses the legislative and regulatory framework within which digital public services must operate, capturing legal constraints, compliance obligations, and the legal instruments that enable or constrain interoperability. This view encompasses ABBs related to legislation, regulations, agreements, and legal frameworks that govern data sharing, service provision, cross-border cooperation, and citizen rights. 

Legal interoperability ensures that organizations can exchange information and collaborate across jurisdictional boundaries while respecting different legal frameworks and meeting mandatory compliance requirements. 

The Legal view includes instruments such as:

- data protection regulations including GDPR
- sector-specific legislation
- cross-border legal agreements enabling mutual recognition of documents and decisions
- accessibility requirements
- intellectual property constraints

EIRA provides several viewpoints that offer a more focused and detailed lens on the legal building blocks as well as how they are combined with the remaining views in EIRA.

.. figure:: ./images/media/eira-legal-view.png
   :width: 100%
   :align: center
   :alt: EIRA Legal view. Legal governance content on the left, legal functional content on the right, and the elements shared by all views in the middle.

   Legal view

.. _organisational-view:

Organisational view
~~~~~~~~~~~~~~~~~~~

The **Organisational View** models how organizations define roles and responsibilities, establish governance mechanisms, and collaborate to deliver digital public services. 

This view models:

- **Digital Business Capabilities** representing what an organization must be able achieve to fulfil its mission
- **Digital Public Services** as the externally visible service offerings delivered to citizens and businesses
- **Business Information** representing the critical data assets that flow through business processes

Organisational interoperability addresses alignment of business processes, information lifecycles, and administrative procedures across organizational boundaries, enabling different entities to work together effectively even when they have different internal structures and mandates.

.. figure:: ./images/media/eira-organisational-view.png
   :width: 100%
   :align: center
   :alt: EIRA Organisational view. Organisational governance content on the left, organisational functional content on the right, and the elements shared by all views in the middle.

   Organisational view

.. _semantic-view:

Semantic view
~~~~~~~~~~~~~

The **Semantic View** ensures that information exchanged between systems and organizations is interpreted consistently and accurately, addressing the meaning, structure, and relationships of data. 

Interoperability is achieved through:

- shared data models
- controlled vocabularies
- domain ontologies
- metadata schemas
- data quality specifications

These enable different systems to understand the information they exchange regardless of differences in internal representations. 

To address Semantic Governance, this view includes elements defining policies for the security and privacy of the information and to govern Master Data, Open Data – including compliance with the FAIR principles: Findable, Accessible, Interoperable, and Reusable – and Portability.

.. figure:: ./images/media/eira-semantic-view.png
   :width: 100%
   :align: center
   :alt: EIRA Semantic view. Semantic governance content on the left, semantic functional content on the right, and the elements shared by all views in the middle.

   Semantic view

Technical view, Application and Infrastructure
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Technical view** is composed by two views, the Application and Infrastructure. The purpose is to better separate concepts.

.. _application-view:

Application view
^^^^^^^^^^^^^^^^

The **Application layer** focuses on application-level capabilities that makes solutions interoperable by design. 

This layer encompasses:

- **Application Components** that implement business functionality
- **Application Services** defining the functionality exposed by applications to other applications or users through well-defined interfaces
- **Application Interfaces** specifying the interaction with Humans or Machine-to-Machine and API specifications

This layer also includes the platform enablers typically offered as shared services.

- Identification and access enabler which encompass the authorisation and authentication of users, systems and services.
- Security enablers that support the implementation and management of security controls.
- Trust Enablers required for cross border transactions (e-signatures and e-seals, Registered Electronic Delivery, integrity verification realised by Trust Service Provisioning)
- Data Exchange services
- other application layer capabilities such as Data Management (ETL, persistence, virtualisation, quality, publication, metadata management, e archiving), Analytics/AI, Translation, Schedule/Agenda Management, and Dataspace Enablers.

.. figure:: ./images/media/eira-technical-application-view.png
   :width: 100%
   :align: center
   :alt: EIRA Technical view, application. Technical governance content on the left. On the right, the Interoperable Digital Solution above the Shared Platform and its groups of enablers.

   Technical view - application

Infrastructure view
^^^^^^^^^^^^^^^^^^^

The **Infrastructure layer** incorporates technology platforms that supports and enables interoperability between Digital Public Services. 

This layer includes:

- **Technology Services** representing infrastructure capabilities such as hosting platforms, networks, and storage
- **Communication Infrastructure** providing the networks and connectivity enabling information exchange between systems
- **Security Infrastructure** delivering authentication, authorization, encryption, firewalls, and other protective mechanisms

Infrastructure interoperability ensures that applications can communicate and exchange data reliably, securely, and efficiently regardless of differences in underlying technology platforms, hosting models including on-premises, cloud, and hybrid approaches, network protocols and connectivity solutions, and security mechanisms and trust frameworks. 

These elements support application-level interoperability through infrastructure capabilities, identify infrastructure dependencies and constraints, plan for scalability, resilience, and performance.

.. figure:: ./images/media/eira-technical-infrastructure-view.png
   :width: 100%
   :align: center
   :alt: EIRA Technical view, infrastructure. Technical governance content on the left. On the right, groups of infrastructure enablers inside a Hosting Facility, above facilities and Wide Area Networking.

   Technical view - infrastructure

Viewpoints
----------

In addition to the four views defined in EIF, EIRA includes a set of viewpoints to address a specific concern referent to an interoperability domain. Each viewpoint combines the relevant elements from the four views to provide a focused lens.

.. _interoperability-dimensions:

Interoperability Dimensions viewpoints
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

These viewpoints are used to describe the three interoperability dimensions and how the different architecture building blocks that enable the different Interoperability Dimensions (Governance, Structural, and Behavioural).

The **Interoperability Structural viewpoint** models the compositional architecture of digital public services, focusing on the components and building blocks that form the structural foundation of interoperable solutions. This viewpoint presents Architecture Building Blocks organised according to their role in the overall system structure, emphasising reusability and component sharing as key principles of interoperability by design.

.. figure:: ./images/media/eira-structural-viewpoint.png
   :width: 100%
   :align: center
   :alt: EIRA Interoperability Structural viewpoint. Building blocks grouped in the Legal, Organisational, Semantic, Technical Application and Technical Infrastructure views.

   Interoperability Structural viewpoint

The **Interoperability Behavioural viewpoint** models the dynamic aspects of digital public services, focusing on how :doc:`Architecture Building Blocks <architecture-building-blocks-abbs>` interact through the exchange of data, information, and knowledge with their environment.

.. figure:: ./images/media/eira-behavioural-viewpoint.png
   :width: 100%
   :align: center
   :alt: EIRA Interoperability Behavioural viewpoint. Building blocks grouped in the Legal, Organisational, Semantic, Technical Application and Technical Infrastructure views.

   Interoperability Behavioural viewpoint

The **Interoperability Governance viewpoint** models the interoperability coordination and governance across organisations and domains, focusing on the decisions and structures to ensure the compliance of all participants with the established frameworks and policies. It features the instruments needed to plan, implement and monitor interoperability efforts without diving into operational details.

.. figure:: ./images/media/eira-governance-viewpoint.png
   :width: 100%
   :align: center
   :alt: EIRA Interoperability Governance viewpoint. Building blocks grouped in Legal, Organisational, Semantic and Technical Governance content.

   Interoperability Governance viewpoint

Other viewpoints defined in EIRA
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Apart from the viewpoints mentioned above, the Reference Architecture defines additional sets of viewpoints, which are focused on providing additional information on key aspects such as Privacy or Security, as well as, providing the high-level definition of the main elements and its relationships in the design of a solution.

The **Interoperability Privacy viewpoint** is dedicated to the privacy aspect of interoperability by introducing privacy into the architecture ensuring that any solution respects the data protection obligations. Here are highlighted the ABBs relevant to designing and evaluating that an architecture complies with the privacy principles and legal requirements such as the General Data Protection Regulation (GDPR). This is crucial for public services to enforce the confidentiality, authenticity, integrity and non-repudiation of information provided by citizens and businesses.

.. figure:: ./images/media/eira-privacy-viewpoint.png
   :width: 100%
   :align: center
   :alt: EIRA Interoperability Privacy viewpoint. Building blocks grouped in the Legal, Organisational, Semantic, Technical and EIF Underlying Principles views.

   Interoperability Privacy viewpoint

The **Interoperability Security viewpoint** focuses on the security and trust aspects of interoperability, ensuring that exchanges between citizens and businesses and public administration are protected and occur in a trustworthy environment. This viewpoint encompasses frameworks, policies and mechanisms that support a secure-by-design approach to designing public services that implement confidentiality, authenticity, integrity and non-repudiation of information it handles and exchanges.

.. figure:: ./images/media/eira-security-viewpoint.png
   :width: 100%
   :align: center
   :alt: EIRA Interoperability Security viewpoint. Building blocks grouped in the Legal, Organisational, Semantic, EIF Underlying Principles, Technical application and Technical infrastructure views.

   Interoperability Security viewpoint

The **High Level viewpoint** provides an executive overview of the architecture, presenting the key building blocks that connect and integrate the four LOST views. The building blocks featured in this viewpoint act as integration points across the architecture, enabling stakeholders to trace relationships and dependencies between different interoperability concerns.

.. figure:: ./images/media/eira-high-level-viewpoint.png
   :width: 100%
   :align: center
   :alt: EIRA High Level viewpoint. Building blocks grouped in the Legal, Organisational, Semantic and Technical views, with the relationships between the views.

   High Level viewpoint

.. _core-viewpoints:

Core viewpoints
---------------

.. note::

   The Core viewpoints are not part of EIRA |eira-version| yet. They will be
   added to EIRA in future versions. They are described here to help
   users understand them and start using them.

The EIRA and eGovERA models describe interoperable solutions in a lot of
detail. This detail is useful, but it can make the models hard to read
for people without a technical background, such as policy officers and
programme managers. Using the models also requires a modelling tool such
as Archi and some knowledge of ArchiMate.

The Core viewpoints make the models easier to understand. They do not
replace the detailed views and viewpoints, they complement them:

- **They reuse existing building blocks.** Each Core viewpoint keeps only
  the minimum set of :doc:`Architecture Building Blocks
  <architecture-building-blocks-abbs>` needed to show the main purpose and
  structure of a solution. No new concepts are added, so the Core
  viewpoints stay fully aligned with EIRA.
- **There is one per view.** The building blocks are grouped by
  :ref:`LOST view <lost-views>`, which gives four Core viewpoints: Legal,
  Organisational, Semantic and Technical – Application.
- **Infrastructure is left out on purpose.** Infrastructure elements add
  little for non-technical readers when they first look at a solution.
  They remain available in the Technical view – infrastructure and in the
  detailed models.
- **They are an entry point.** Users start with a Core viewpoint to get a
  high-level picture. When they need more detail, they move to the
  matching view, and then to the complete solution model.

The Core viewpoints were defined and tested in interventions, which are
specific actions carried out with a Member State or a European
organisation for a specific purpose. They were tested in the `ViDA
(e-invoicing) <https://interoperable-europe.ec.europa.eu/collection/interoperability-architecture-solutions/news/dg-taxud-and-digit-strengthen-tax-systems-interoperability>`__
and `MyHealth@MyHands <https://interoperable-europe.ec.europa.eu/collection/interoperability-architecture-solutions/news/digit-and-myhealthmyhands-cooperate-secure-health-management>`__
interventions, and the feedback received was used to improve them.

Legal Core viewpoint
~~~~~~~~~~~~~~~~~~~~

The **Legal Core viewpoint** shows the main legal and policy elements
that frame the solution. It helps non-technical readers understand the
policy context, the objectives the solution supports, and the legal acts
that give it a legal basis or set constraints.

It uses three building blocks:

- **Public Policy:** the wider policy context of the solution.
- **Public Policy Objective:** the specific goals the solution helps to
  achieve.
- **Legal Act:** the laws, regulations or other binding legal instruments
  that support or affect those policies.

The relevant policy maps, policy objectives and legal acts can be listed
next to these building blocks. For more legal detail, see the
:ref:`Legal view <legal-view>`.

.. figure:: ./images/media/eira-legal-core-viewpoint.png
   :width: 100%
   :align: center
   :alt: EIRA Legal Core viewpoint. A Legal Act realises a Public Policy, which is linked to a Public Policy Objective. Empty groups are provided to list the policy map, the policy objectives and the legal acts.

   Legal Core viewpoint

Organisational Core viewpoint
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Organisational Core viewpoint** shows the main organisational
elements involved in providing and using a Digital Public Service. It
helps non-technical readers understand who takes part, how the service
is provided and used, and which business capabilities and information
are involved.

It uses seven building blocks:

- **Digital Public Service:** the service itself.
- **Digital Public Service Provider** and **Digital Public Service
  Consumer:** the parties that provide and use the service.
- **Digital Public Service Delivery** and **Digital Public Service
  Delivery Model:** how the service is delivered.
- **Digital Business Capability:** the capabilities needed to support the
  service.
- **Information:** the information exchanged or managed.

For more organisational detail, see the :ref:`Organisational view
<organisational-view>`.

.. figure:: ./images/media/eira-organisational-core-viewpoint.png
   :width: 100%
   :align: center
   :alt: EIRA Organisational Core viewpoint. The Digital Public Service is delivered through a Digital Public Service Delivery and its Delivery Model, which connect the Provider and the Consumer. The service uses Information and Digital Business Capabilities. Empty groups are provided to list consumers, providers, services, information and capabilities.

   Organisational Core viewpoint

Semantic Core viewpoint
~~~~~~~~~~~~~~~~~~~~~~~

The **Semantic Core viewpoint** shows the main elements needed to
understand how data is described, structured and interpreted in the
solution. It helps non-technical readers identify the concepts that give
everyone the same understanding of the information, without needing to
know semantic modelling techniques.

It uses seven building blocks:

- **Data:** the information handled by the solution.
- **Dataset:** related data grouped in a structured form.
- **Metadata:** information that describes the data.
- **Ontology** and **Vocabulary:** shared meanings of concepts and terms
  across systems and organisations.
- **Data Mapping:** the links between different data structures or
  semantic models.
- **Data Representation:** how data is expressed or formatted to be
  exchanged and used.

For more semantic detail, see the :ref:`Semantic view <semantic-view>`.

.. figure:: ./images/media/eira-semantic-core-viewpoint.png
   :width: 100%
   :align: center
   :alt: EIRA Semantic Core viewpoint. Data is at the centre. It is part of a Dataset, is described by an Ontology and a Vocabulary, has Metadata, and is linked to a Data Representation. Metadata includes Data Mapping.

   Semantic Core viewpoint

Technical – Application Core viewpoint
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Technical – Application Core viewpoint** shows the main
application elements of the solution. It gives non-technical readers a
high-level picture of how the solution is built, without the full
complexity of the technical architecture.

It shows:

- **Interoperable Digital Solution:** the solution as a whole, made up of
  one or more **Digital Solutions**.
- **Human Interface** and **Machine-to-Machine Interface:** how people and
  other systems use the solution.
- **Shared Platform:** common application capabilities that the Digital
  Solutions can reuse, organised in groups of enablers: API, user
  experience management, trust, test, observability and monitoring,
  knowledge discovery, orchestration, data exchange, translation,
  analytics, artificial intelligence, privacy, digital workplace, data
  management, dataspace and security enablers.

For more technical detail, see the :ref:`Technical view – application
<application-view>`.

.. figure:: ./images/media/eira-technical-application-core-viewpoint.png
   :width: 100%
   :align: center
   :alt: EIRA Technical – Application Core viewpoint. The Interoperable Digital Solution contains a Machine to Machine Interface and a Human Interface that serve a Digital Solution. It uses a Shared Platform with sixteen empty groups of enablers, from API Enablers to Security Enablers.

   Technical – Application Core viewpoint

.. _views-vs-viewpoints:

Views and viewpoints, differences and purposes
----------------------------------------------

EIRA and eGovERA follow the meaning of views and viewpoints used in
ArchiMate and in ISO/IEC/IEEE 42010 (see :ref:`Diving into core
components <core-components>`):

- A **viewpoint** is a set of rules for building a view: which
  building blocks to include, how to show them, and which concern it
  answers.
- A **view** is the result: a picture of the architecture built
  following those rules.

In EIRA, the word "view" is also used in a second, EIRA-specific way:
the **LOST views** (Legal, Organisational, Semantic and Technical) are
the four parts into which all building blocks are organised. The
Technical view is shown in two parts, application and infrastructure.
Every building block belongs to exactly one LOST view.

The **viewpoints** in EIRA cut across these parts. Each one answers one
concern, such as security or privacy, and picks the building blocks it
needs from all the LOST views.

.. figure:: ./images/media/eira-views-and-viewpoints.svg
   :width: 100%
   :align: center
   :alt: LOST views and EIRA viewpoints. Four rows stand for the Legal, Organisational, Semantic and Technical views. Three columns stand for the Privacy, Security and High Level viewpoints. Each column crosses all four rows and picks building blocks from every view.

   LOST views and EIRA viewpoints (illustration: the dots do not show real building blocks)

The table below sums up the differences.

.. list-table::
   :header-rows: 1
   :stub-columns: 1
   :widths: 28 36 36

   * -
     - LOST view
     - EIRA viewpoint
   * - What it organises
     - All building blocks of one dimension
     - The building blocks relevant to one concern
   * - How many dimensions
     - One (Legal, Organisational, Semantic or Technical)
     - Usually several
   * - Can a building block appear in more than one?
     - No, each block belongs to one view
     - Yes, the same block can appear in several viewpoints
   * - Examples
     - Legal view, Semantic view
     - Security, Privacy, High Level and Core viewpoints
   * - Where in this chapter
     - :ref:`Views <lost-views>`
     - :ref:`Viewpoints <interoperability-dimensions>` and :ref:`Core viewpoints <core-viewpoints>`
