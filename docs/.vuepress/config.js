const { description } = require('../../package')

// Determine if we're in PR preview mode
const isPrPreview = process.env.VUEPRESS_IS_PR === 'true'

// Set base URL for PR previews
const base = isPrPreview ? `/pr/${process.env.VUEPRESS_PR_NUMBER}/` : '/'

module.exports = {
  /**
   * Ref：https://v1.vuepress.vuejs.org/config/#title
   */
  title: 'Mojaloop Documentation',
  /**
   * Ref：https://v1.vuepress.vuejs.org/config/#description
   */
  description: description,

  /**
   * Base URL for the site
   * 
   * ref：https://v1.vuepress.vuejs.org/config/#base
   */
  base,

  /**
   * Extra tags to be injected to the page HTML `<head>`
   *
   * ref：https://v1.vuepress.vuejs.org/config/#head
   */
  head: [
    ['meta', { name: 'theme-color', content: '#00a3ff' }],
    ['meta', { name: 'apple-mobile-web-app-capable', content: 'yes' }],
    ['meta', { name: 'apple-mobile-web-app-status-bar-style', content: 'black' }]
  ],

  theme: 'titanium',

  /**
   * Theme configuration, here is the default theme configuration for VuePress.
   *
   * ref：https://v1.vuepress.vuejs.org/theme/default-theme-config.html
   */
  themeConfig: {
    repo: 'https://github.com/mojaloop/documentation/',
    docsBranch: 'master',
    editLinks: true,
    docsDir: 'docs',
    editLinkText: 'Edit this page on GitHub',
    smoothScroll: true,
    logo: '/mojaloop_logo_med.png',
    sidebarDepth: 2,
    lastUpdated: true,
    footerCopyright: 'Apache 2.0 Licensed | Copyright © 2020 - 2024 Mojaloop Foundation',
    isPrPreview: isPrPreview,
    prNumber: process.env.VUEPRESS_PR_NUMBER || '',
    locales: {
      '/': {
        selectText: 'Languages',
        label: 'English',
        editLinkText: 'Edit this page on GitHub',
        lastUpdated: 'Last Updated',
        nav: [
          { text: 'Adoption', link: '/adoption/' },
          { text: 'Community', link: '/community/' },
          { text: 'Technical', link: '/technical/' },
          { text: 'Product', link: '/product/' },
          { text: 'Training Program', link: 'https://mojaloop.io/mojaloop-training-program/' }
        ],
      },
      '/fr/': {
        selectText: 'Langues',
        label: 'Français',
        editLinkText: 'Modifier cette page sur GitHub',
        lastUpdated: 'Dernière mise à jour',
        nav: [
          { text: 'Adoption', link: '/fr/adoption/' },
          { text: 'Communauté', link: '/fr/community/' },
          { text: 'Technique', link: '/fr/technical/' },
          { text: 'Produit', link: '/fr/product/' },
          { text: 'Programme de formation', link: 'https://mojaloop.io/mojaloop-training-program/' }
        ],
      },
      '/es/': {
        selectText: 'Idiomas',
        label: 'Español',
        editLinkText: 'Editar esta página en GitHub',
        lastUpdated: 'Última actualización',
        nav: [
          { text: 'Adopción', link: '/es/adoption/' },
          { text: 'Comunidad', link: '/es/community/' },
          { text: 'Técnico', link: '/es/technical/' },
          { text: 'Producto', link: '/es/product/' },
          { text: 'Programa de formación', link: 'https://mojaloop.io/mojaloop-training-program/' }
        ],
      },
    },
    nav: [
      { text: 'Adoption', link: '/adoption/' },
      { text: 'Community', link: '/community/' },
      { text: 'Technical', link: '/technical/' },
      { text: 'Product', link: '/product/' },
      { text: 'Training Program', link: 'https://mojaloop.io/mojaloop-training-program/' }
    ],
    // Ref: https://vuepress.vuejs.org/theme/default-theme-config.html#sidebar
    sidebar: {
      '/adoption/': [
        {
          title: 'Scheme Guide',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['Scheme/platform-operating-guideline', 'Platform Operating Guideline Template'],
            ['Scheme/scheme-business-rules', 'Scheme Business Rules Template'],
            ['Scheme/scheme-key-choices', 'Scheme Key Choices'],
            ['Scheme/scheme-participation-agreement', 'Scheme Participation Agreement Template'],
            ['Scheme/scheme-uniform-glossary', 'Uniform Glossary Template'],
          ]
        },
        {
          title: 'Hub Operations Guide',
          // path: './HubOperations/TechOps/tech-ops-introduction',
          collapsable: false, // optional, defaults to true
          sidebarDepth: 1,    // optional, defaults to 1
          children: [
            {
              title: 'Technical Operations Guide',
              collapsable: true,
              // path: 'HubOperations/TechOps/tech-ops-introduction',
              sidebarDepth: 2,
              children: [
                'HubOperations/TechOps/tech-ops-introduction',
                'HubOperations/TechOps/incident-management',
                'HubOperations/TechOps/problem-management',
                'HubOperations/TechOps/change-management',
                'HubOperations/TechOps/release-management',
                'HubOperations/TechOps/defect-triage',
                'HubOperations/TechOps/key-terms-kpis',
                'HubOperations/TechOps/incident-management-escalation-matrix',
                'HubOperations/TechOps/service-level-agreements'
              ]
            },
            {
              title: 'Settlement Management Guide',
              collapsable: true,
              // path: './HubOperations/Settlement/settlement-management-introduction',
              sidebarDepth: 2,
              children: [
                'HubOperations/Settlement/settlement-management-introduction',
                'HubOperations/Settlement/settlement-basic-concepts',
                'HubOperations/Settlement/ledgers-in-the-hub',
              ]
            },
            {
              title: 'Guide to Finance Portal v2',
              collapsable: true,
              // path: './HubOperations/Onboarding/busops-portal-introduction',
              sidebarDepth: 2,
              children: [
                'HubOperations/Portalv2/busops-portal-introduction',
                'HubOperations/Portalv2/settlement-business-process',
                'HubOperations/Portalv2/accessing-the-portal',
                'HubOperations/Portalv2/managing-windows',
                'HubOperations/Portalv2/settling',
                'HubOperations/Portalv2/checking-settlement-details',
                'HubOperations/Portalv2/monitoring-dfsp-financial-details',
                'HubOperations/Portalv2/enabling-disabling-transactions',
                'HubOperations/Portalv2/recording-funds-in-out',
                'HubOperations/Portalv2/updating-ndc',
                'HubOperations/Portalv2/searching-for-transfer-data'
              ]
            },
            {
              title: 'Role-Based Access Control',
              collapsable: true,
              // path: './HubOperations/RBAC/Role-based-access-control',
              sidebarDepth: 2,
              children: [
                'HubOperations/RBAC/Role-based-access-control'
              ]
            },
            {
              title: 'Onboarding Guide for the Hub Operator',
              collapsable: true,
              // path: './HubOperations/Onboarding/onboarding-introduction',
              sidebarDepth: 2,
              children: [
                'HubOperations/Onboarding/onboarding-introduction',
                'HubOperations/Onboarding/business-onboarding',
                'HubOperations/Onboarding/technical-onboarding',
              ]
            }
          ]
        }
      ],
      '/community/': [
        {
          title: 'Community',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['contributing/contributors-guide', 'Welcome to the community'],
            ['mojaloop-roadmap', 'Product Roadmap'],
            ['mojaloop-publications', 'Mojaloop Publications']
          ]
        },
        {
          title: 'Contributing',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['contributing/contributors-guide', 'Contributors\' Guide'],
            ['contributing/product-engineering-process', 'Product Engineering Process'],
            ['contributing/design-review', 'Technical Design & Code Review'],
            ['contributing/consequential-change-process', 'Consequential Change Process'],
            ['contributing/critical-change-process', 'Critical Change Process'],
            ['contributing/new-contributor-checklist', 'New Contributor Checklist'],
            ['contributing/pr-guidance', 'Pull Request Guidance'],
            ['contributing/triaging-bugs', 'Triaging Bugs'],
            ['contributing/translations/locales/es', 'Spanish Locale Guide'],
            ['contributing/code-of-conduct', 'Code of Conduct'],
            ['contributing/signing-the-cla', 'Signing the CLA'],
            ['contributing/cvd', 'Disclosing Security Vulnerabilities'],
          ]
        },
        {
          title: 'Standards',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['standards/guide', 'Our Standards'],
            ['standards/invariants', 'Mojaloop Invariants'],
            ['standards/versioning', 'Versioning'],
            ['standards/creating-new-features', 'Creating New Features'],
            ['standards/ai_policy', "AI Policy"],
          ]
        },
        {
          title: 'Tools and Technologies',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['tools/tools-and-technologies', 'Tools'],
            ['tools/pragmatic-rest', 'Pragmatic Rest'],
            ['tools/code-quality-metrics', 'Code Quality Metrics'],
            ['tools/automated-testing', 'Automated Testing'],
            ['tools/cybersecurity', 'Cybersecurity'],
          ]
        },
        {
          title: 'Documentation',
          collapsable: false,
          children: [
            ['documentation/standards', 'Standards'],
            ['documentation/api-documentation', 'API Documentation'],
            ['documentation/style-guide', 'Style Guide'],
          ]
        },
        {
          title: 'Archive',
          collapsable: false,
          sidebarDepth: 4,
          children: [
            {
              title: 'Notes Archive',
              collapsable: true,
              path: 'archive/notes/',
              children: [
                ['archive/notes/ccb-notes', 'CCB Notes'],
                ['archive/notes/da-notes', 'Meeting Notes'],
                ['archive/notes/scrum-of-scrum-notes', 'Scrum Notes']
              ]
            },
            {
              title: 'Discussion Docs Archive',
              collapsable: true,
              path: 'archive/discussion-docs/',
              children: [
                {
                  title: 'PI 10',
                  collapsable: true,
                  children: [
                    ['archive/discussion-docs/performance-project', 'Performance Project'],
                    ['archive/discussion-docs/code-improvement', 'Code Improvement Project'],
                    ['archive/discussion-docs/cross-border', 'Cross Border Project'],
                    ['archive/discussion-docs/psip-project', 'PSIP Project']
                  ]
                },
                {
                  title: 'PI 9',
                  collapsable: true,
                  children: [
                    ['archive/discussion-docs/versioning-draft-proposal', 'Versioning Draft Proposal'],
                  ]
                },
                {
                  title: 'PI 8',
                  collapsable: true,
                  children: [
                    ['archive/discussion-docs/cross-border-day-1', 'CB Day 1 Meeting Notes'],
                    ['archive/discussion-docs/cross-border-day-2', 'CB Day 2 Meeting Notes'],
                    ['archive/discussion-docs/iso-integration', 'ISO Integration Overview'],
                    ['archive/discussion-docs/mojaloop-decimal', 'Mojaloop Decimal Type']
                  ]
                },
                {
                  title: 'PI 7',
                  collapsable: true,
                  children: [
                    ['archive/discussion-docs/workbench', 'Workbench Workstream'],
                  ]
                }
              ]
            },
          ]
        }
      ],
      '/technical/': [
        {
          title: 'Mojaloop Technical Overview',
          collapsable: false,
          sidebarDepth: 1,
          children: [
            {
              title: "Deployment Guide",
              // path: 'technical/deployment-guide/readme',
              collapsible: true,
              sidebarDepth: 2,
              children: [
                ['technical/deployment-guide/', 'Deploying Mojaloop'],
                ['technical/deployment-guide/Production_Infrastructure_Guide', 'Production Infrastructure Guide'],
                'technical/deployment-guide/deployment-troubleshooting',
                'technical/deployment-guide/upgrade-strategy-guide',
                'technical/deployment-guide/mojaloop-repository-update-guide'
              ]
            },
            {
              title: "Mojaloop Hub",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                ['technical/overview/', 'Mojaloop Component Overview'],
                'technical/overview/components-PI14',
                'technical/overview/components-PI12',
                'technical/overview/components-PI11',
                'technical/overview/components-PI8',
                'technical/overview/components-PI7',
                'technical/overview/components-PI6',
                'technical/overview/components-PI5',
                'technical/overview/components-PI3'
              ]
            },
            {
              title: "Transfer Journey",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                ['technical/transfer-journey/', 'Overview'],
                ['technical/transfer-journey/discovery', 'Phase 1 · Discovery'],
                ['technical/transfer-journey/quote', 'Phase 2 · Quote'],
                ['technical/transfer-journey/transfer-prepare', 'Phase 3 · Transfer Prepare'],
                ['technical/transfer-journey/transfer-fulfil', 'Phase 3 · Fulfil and Commit'],
                ['technical/transfer-journey/reference', 'Reference']
              ]
            },
            {
              title: "Mojaloop Releases",
              path: "technical/releases"
            },
            {
              title: "Account Lookup Service",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                ['technical/account-lookup-service/', 'Overview'],
                'technical/account-lookup-service/als-get-participants',
                'technical/account-lookup-service/als-post-participants',
                'technical/account-lookup-service/als-post-participants-batch',
                'technical/account-lookup-service/als-del-participants',
                'technical/account-lookup-service/als-get-parties',
              ]
            },
            {
              title: "Quoting Service",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                ['technical/quoting-service/', 'Overview'],
                'technical/quoting-service/qs-get-quotes',
                'technical/quoting-service/qs-post-quotes',
                'technical/quoting-service/qs-get-bulk-quotes',
                'technical/quoting-service/qs-post-bulk-quotes'
              ]
            },
            {
              title: "Central Ledger",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: "Overview",
                  path: "technical/central-ledger/"
                },
                {
                  title: "Admin Operations",
                  collapsable: true,
                  children: [
                    {
                      title: "Overview",
                      path: "technical/central-ledger/admin-operations/",
                    },
                    {
                      title: "POST Participant Limit",
                      path: "technical/central-ledger/admin-operations/1.0.0-post-participant-position-limit"
                    },
                    {
                      title: "GET Participant Limit Details",
                      path: "technical/central-ledger/admin-operations/1.1.0-get-participant-limit-details"
                    },
                    {
                      title: "GET All Participant Limits",
                      path: "technical/central-ledger/admin-operations/1.0.0-get-limits-for-all-participants"
                    },
                    {
                      title: "POST Participant limits",
                      path: "technical/central-ledger/admin-operations/1.1.0-post-participant-limits"
                    },
                    {
                      title: "GET Transfer Status",
                      path: "technical/central-ledger/admin-operations/1.1.5-get-transfer-status"
                    },
                    {
                      title: "POST Participant Callback",
                      path: "technical/central-ledger/admin-operations/3.1.0-post-participant-callback-details"
                    },
                    {
                      title: "GET Participant Callback",
                      path: "technical/central-ledger/admin-operations/3.1.0-get-participant-callback-details"
                    },
                    {
                      title: "GET Participant Position",
                      path: "technical/central-ledger/admin-operations/4.1.0-get-participant-position-details"
                    },
                    {
                      title: "GET All Participants Positions",
                      path: "technical/central-ledger/admin-operations/4.2.0-get-positions-of-all-participants"
                    }
                  ]
                },
                {
                  title: "Transfers Operations",
                  collapsable: true,
                  children: [
                    {
                      title: "Overview",
                      path: "technical/central-ledger/transfers/"
                    },
                    {
                      title: "Prepare Handler",
                      collapsable: true,
                      children: [
                        {
                          title: "Overview",
                          path: "technical/central-ledger/transfers/1.1.0-prepare-transfer-request"
                        },
                        {
                          title: "Prepare Handler Consume",
                          path: "technical/central-ledger/transfers/1.1.1.a-prepare-handler-consume"
                        }
                      ]
                    },
                    {
                      title: "Prepare Position Handler",
                      path: "technical/central-ledger/transfers/1.3.0-position-handler-consume"
                    },
                    {
                      title: "Prepare Position Handler v1.1",
                      collapsable: true,
                      children: [
                        {
                          title: "Overview",
                          path: "technical/central-ledger/transfers/1.3.0-position-handler-consume-v1.1"
                        },
                        {
                          title: "Prepare Position Handler",
                          path: "technical/central-ledger/transfers/1.3.1-prepare-position-handler-consume"
                        },
                        {
                          title: "Position Handler Consume",
                          path: "technical/central-ledger/transfers/1.1.2.a-position-handler-consume"
                        }
                      ]
                    },
                    {
                      title: "Fulfil Handler",
                      path: "technical/central-ledger/transfers/2.1.0-fulfil-transfer-request"
                    },
                    {
                      title: "Fulfil Handler v1.1",
                      collapsable: true,
                      children: [
                        {
                          title: "Overview",
                          path: "technical/central-ledger/transfers/2.1.0-fulfil-transfer-request-v1.1"
                        },
                        {
                          title: "Fulfil Handler Consume",
                          path: "technical/central-ledger/transfers/2.1.1-fulfil-handler-consume"
                        },
                        {
                          title: "Fulfil Handler Consume v1.1",
                          path: "technical/central-ledger/transfers/2.1.1-fulfil-handler-consume-v1.1"
                        }
                      ]
                    },
                    {
                      title: "Fulfil Position Handler",
                      collapsable: true,
                      children: [
                        {
                          title: "Overview",
                          path: "technical/central-ledger/transfers/1.3.0-position-handler-consume"
                        },
                        {
                          title: "Fulfil Position Handler",
                          path: "technical/central-ledger/transfers/1.3.2-fulfil-position-handler-consume"
                        },
                        {
                          title: "Fulfil Position Handler v1.1",
                          path: "technical/central-ledger/transfers/1.3.2-fulfil-position-handler-consume-v1.1"
                        }
                      ]
                    },
                    {
                      title: "Fulfil Reject Transfer",
                      collapsable: true,
                      children: [
                        {
                          title: "Overview",
                          path: "technical/central-ledger/transfers/2.2.0-fulfil-reject-transfer"
                        },
                        {
                          title: "Fulfil Reject Transfer (a)",
                          path: "technical/central-ledger/transfers/2.2.0.a-fulfil-abort-transfer"
                        },
                        {
                          title: "Fulfil Handler (Reject-Abort)",
                          path: "technical/central-ledger/transfers/2.2.1-fulfil-reject-handler"
                        }
                      ]
                    },
                    {
                      title: "Fulfil Reject Transfer v1.1",
                      collapsable: true,
                      children: [
                        {
                          title: "Overview",
                          path: "technical/central-ledger/transfers/2.2.0-fulfil-reject-transfer-v1.1"
                        },
                        {
                          title: "Fulfil Reject Transfer (a) v1.1",
                          path: "technical/central-ledger/transfers/2.2.0.a-fulfil-abort-transfer-v1.1"
                        },
                        {
                          title: "Fulfil Handler (Reject-Abort) v1.1",
                          path: "technical/central-ledger/transfers/2.2.1-fulfil-reject-handler-v1.1"
                        }
                      ]
                    },
                    {
                      title: "Notifications",
                      collapsable: true,
                      children: [
                        {
                          title: "Notification to Participant (a)",
                          path: "technical/central-ledger/transfers/1.1.4.a-send-notification-to-participant"
                        },
                        {
                          title: "Notification to Participant (a) - v1.1",
                          path: "technical/central-ledger/transfers/1.1.4.a-send-notification-to-participant-v1.1"
                        },
                        {
                          title: "Notification to Participant (b)",
                          path: "technical/central-ledger/transfers/1.1.4.b-send-notification-to-participant"
                        }
                      ]
                    },
                    {
                      title: "Reject/Abort",
                      collapsable: true,
                      children: [
                        {
                          title: "Abort Position Handler",
                          path: "technical/central-ledger/transfers/1.3.3-abort-position-handler-consume"
                        }
                      ]
                    },
                    {
                      title: "Timeout",
                      collapsable: true,
                      children: [
                        {
                          title: "Transfer Timeout",
                          path: "technical/central-ledger/transfers/2.3.0-transfer-timeout"
                        },
                        {
                          title: "Timeout Handler Consume",
                          path: "technical/central-ledger/transfers/2.3.1-timeout-handler-consume"
                        }
                      ]
                    },
                  ]
                },
                {
                  title: "FX Transfer Operations",
                  collapsable: true,
                  children: [
                    {
                      title: "Overview",
                      path: "central-fx-transfers/transfers/"
                    },
                    {
                      title: "FX Prepare Handler",
                      collapsable: true,
                      children: [
                        {
                          title: "Overview",
                          path: "central-fx-transfers/transfers/1.1.0-fx-prepare-transfer-request"
                        },
                        {
                          title: "FX Prepare Handler Consume",
                          path: "central-fx-transfers/transfers/1.1.1.a-fx-prepare-handler-consume"
                        }
                      ]
                    },
                    {
                      title: "FX Position Handler",
                      path: "central-fx-transfers/transfers/1.1.2.a-fx-position-handler-consume"
                    },
                    {
                      title: "FX Fulfil Handler",
                      path: "central-fx-transfers/transfers/2.1.0-fx-fulfil-transfer-request"
                    },
                    {
                      title: "Notifications process",
                      path: "central-fx-transfers/transfers/1.1.4.a-send-notification-to-participant-v2.0"
                    },
                    {
                      title: "Reject/Abort",
                      path: "central-fx-transfers/transfers/2.2.0-fx-fulfil-reject-transfer"
                    }
                  ]
                },
                {
                  title: "Bulk Transfers Operations",
                  collapsable: true,
                  children: [
                    {
                      title: "Overview",
                      path: "technical/central-bulk-transfers/"
                    },
                    {
                      title: "Bulk Prepare",
                      collapsable: true,
                      children: [
                        {
                          title: "Overview",
                          path: "technical/central-bulk-transfers/transfers/1.1.0-bulk-prepare-transfer-request-overview"
                        },
                        {
                          title: "Bulk Prepare Handler",
                          path: "technical/central-bulk-transfers/transfers/1.1.1-bulk-prepare-handler-consume"
                        }
                      ]
                    },
                    {
                      title: "Prepare Handler",
                      collapsable: true,
                      path: "technical/central-bulk-transfers/transfers/1.2.1-prepare-handler-consume-for-bulk"
                    },
                    {
                      title: "Position Handler",
                      collapsable: true,
                      children: [
                        {
                          title: "Overview",
                          path: "technical/central-bulk-transfers/transfers/1.3.0-position-handler-consume-overview"
                        },
                        {
                          title: "Prepare Position Handler Consume",
                          path: "technical/central-bulk-transfers/transfers/1.3.1-prepare-position-handler-consume"
                        },
                        {
                          title: "Fulfil Position Handler Consume",
                          path: "technical/central-bulk-transfers/transfers/2.3.1-fulfil-position-handler-consume"
                        },
                        {
                          title: "Fulfil Abort Position Handler Consume",
                          path: "technical/central-bulk-transfers/transfers/2.3.2-position-consume-abort"
                        }
                      ]
                    },
                    {
                      title: "Bulk Fulfil Handler",
                      collapsable: true,
                      children: [
                        {
                          title: "Overview",
                          path: "technical/central-bulk-transfers/transfers/2.1.0-bulk-fulfil-transfer-request-overview"
                        },
                        {
                          title: "Bulk Fulfil Handler Consume",
                          path: "technical/central-bulk-transfers/transfers/2.1.1-bulk-fulfil-handler-consume"
                        },
                        {
                          title: "Fulfil Handler - Commit",
                          path: "technical/central-bulk-transfers/transfers/2.2.1-fulfil-commit-for-bulk"
                        },
                        {
                          title: "Fulfil Handler - Reject/Abort",
                          path: "technical/central-bulk-transfers/transfers/2.2.2-fulfil-abort-for-bulk"
                        }
                      ]
                    },
                    {
                      title: "Bulk Processing Handler",
                      path: "technical/central-bulk-transfers/transfers/1.4.1-bulk-processing-handler"
                    },
                    {
                      title: "Notifications",
                      collapsable: true,
                      children: [
                        {
                          title: "Notification to Participant (a)",
                          path: "technical/central-ledger/transfers/1.1.4.a-send-notification-to-participant"
                        },
                        {
                          title: "Notification to Participant (b)",
                          path: "technical/central-ledger/transfers/1.1.4.b-send-notification-to-participant"
                        }
                      ]
                    },
                    {
                      title: "Timeout",
                      collapsable: true,
                      children: [
                        {
                          title: "Overview",
                          path: "technical/central-bulk-transfers/transfers/3.1.0-transfer-timeout-overview-for-bulk"
                        },
                        {
                          title: "Timeout Handler Consume",
                          path: "technical/central-bulk-transfers/transfers/3.1.1-transfer-timeout-handler-consume"
                        }
                      ]
                    },
                    {
                      title: "Bulk Abort Overview",
                      path: "technical/central-bulk-transfers/transfers/4.1.0-transfer-abort-overview-for-bulk"
                    },
                    {
                      title: "Get Bulk Transfer Overview",
                      path: "technical/central-bulk-transfers/transfers/5.1.0-transfer-get-overview-for-bulk"
                    }
                  ]
                }
              ]
            },
            {
              // TODO: Placeholder and temporary link for this section until it can be migrated from legacy docs.
              title: 'Central Settlement Services',
              path: 'https://docs.mojaloop.io/legacy/mojaloop-technical-overview/central-settlements/'
            },
            {
              title: "Transaction Requests Service",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: "Overview",
                  path: "technical/transaction-requests-service/"
                },
                {
                  title: "GET Transaction Requests",
                  path: "technical/transaction-requests-service/transaction-requests-get"
                },
                {
                  title: "POST Transaction Requests",
                  path: "technical/transaction-requests-service/transaction-requests-post"
                },
                {
                  title: "Authorizations",
                  path: "technical/transaction-requests-service/authorizations"
                }
              ]
            },
            {
              title: "Central Event Processor Service",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: "Overview",
                  path: "technical/central-event-processor/"
                },
                {
                  title: "Event Handler (Placeholder)",
                  path: "technical/central-event-processor/event-handler-placeholder"
                },
                {
                  title: "Notification Handler for Rejections",
                  path: "technical/central-event-processor/notification-handler-for-rejections"
                },
                {
                  title: "Signature Validation",
                  path: "technical/central-event-processor/signature-validation"
                }
              ]
            },
            {
              title: "Event Framework",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: "Overview",
                  path: "technical/event-framework/"
                },
                {
                  title: "Event Stream Processor",
                  path: "technical/event-stream-processor/"
                }
              ]
            },
            {
              title: "Security & vulnerability management",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: "Security Overview",
                  path: "technical/security/security-overview"
                },
                {
                  title: "Dependency vulnerability management",
                  path: "technical/security/dependency-vulnerability-management"
                }
              ]
            },
            {
              title: "SDK Scheme Adapter",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: "Overview",
                  path: "technical/sdk-scheme-adapter/"
                },
                {
                  title: "Integration Flow Patterns",
                  path: "technical/sdk-scheme-adapter/IntegrationFlowPatterns"
                },
                {
                  title: "Request To Pay - support",
                  path: "technical/sdk-scheme-adapter/RequestToPay"
                },
                {
                  title: "Bulk Integration Flow Patterns",
                  path: "technical/sdk-scheme-adapter/IntegrationBulkFlowPatterns"
                },
                {
                  title: "Usage tests",
                  path: "technical/sdk-scheme-adapter/usage/"
                },
                {
                  title: "Support for Bulk Transfers",
                  collapsable: true,
                  sidebarDepth: 2,
                  children: [
                    {
                      title: "Overview",
                      path: "technical/sdk-scheme-adapter/BulkEnhancements/"
                    },
                    {
                      title: "API",
                      path: "technical/sdk-scheme-adapter/BulkEnhancements/SDKBulk-API-Design"
                    }, {
                      title: "DDD & Event Sourcing Design",
                      path: "technical/sdk-scheme-adapter/BulkEnhancements/SDKBulk-EventSourcing-Design"
                    }, {
                      title: "Tests",
                      path: "technical/sdk-scheme-adapter/BulkEnhancements/SDKBulk-Tests"
                    }
                  ]
                }
              ]
            },
            {
              title: "ML Testing Toolkit",
              collapsable: true,
              children: [
                {
                  title: "Overview",
                  path: "technical/ml-testing-toolkit/"
                }
              ]
            }
          ]
        },
        {
          title: 'Reference architecture',
          // path: './HubOperations/TechOps/tech-ops-introduction',
          collapsable: true, // optional, defaults to true
          sidebarDepth: 1,    // optional, defaults to 1
          children: [
            {
              title: 'Bounded Contexts',
              // path: 'reference-architecture/boundedContexts/',      // optional, link of the title, which should be an absolute path and must exist
              //collapsable: false,
              initialOpenGroupIndex: -1,
              children: [
                {
                  title: 'Common Terms & Conventions',
                  path: 'reference-architecture/boundedContexts/commonTermsConventions/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Account Lookup & Discovery',
                  path: 'reference-architecture/boundedContexts/accountLookupAndDiscovery/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Accounts & Balances',
                  path: 'reference-architecture/boundedContexts/accountsAndBalances/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Quoting/Agreements',
                  path: 'reference-architecture/boundedContexts/quotingAgreement/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Auditing',
                  path: 'reference-architecture/boundedContexts/auditing/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'FSP Interop API',
                  path: 'reference-architecture/boundedContexts/fspInteropApi/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Logging',
                  path: 'reference-architecture/boundedContexts/logging/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Notifications And Alerts',
                  path: 'reference-architecture/boundedContexts/notificationsAndAlerts/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Participant Lifecycle Management',
                  path: 'reference-architecture/boundedContexts/participantLifecycleManagement/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                //{
                //  title: 'Platform Monitoring',
                //  path: '/boundedContexts/platformMonitoring/',      // optional, link of the title, which should be an absolute path and must exist
                // children: [ /* ... */ ],
                //},
                {
                  title: 'Reporting',
                  path: 'reference-architecture/boundedContexts/reporting/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Scheduling',
                  path: 'reference-architecture/boundedContexts/scheduling/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Security',
                  path: 'reference-architecture/boundedContexts/security/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Settlements',
                  path: 'reference-architecture/boundedContexts/settlements/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Third Party API',
                  path: 'reference-architecture/boundedContexts/thirdPartyApi/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Transfers',
                  path: 'reference-architecture/boundedContexts/transfers/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
              ],
            },
            {
              title: 'Common Interface List',
              path: 'reference-architecture/boundedContexts/commonInterfaces/',      // optional, link of the title, which should be an absolute path and must exist
              // children: [ /* ... */ ],
            },


            {
              title: 'How to Implement',
              path: 'reference-architecture/howToImplement/',      // optional, link of the title, which should be an absolute path and must exist
              // children: [ /* ... */ ],
            },
            {
              title: 'Glossary',
              path: 'reference-architecture/glossary/',      // optional, link of the title, which should be an absolute path and must exist
              // children: [ /* ... */ ],
            },
            {
              title: 'Further Reading',
              path: 'reference-architecture/furtherReading/',      // optional, link of the title, which should be an absolute path and must exist
              // children: [ /* ... */ ],
            }
          ]
        },
        {
          title: 'Mojaloop APIs',
          collapsable: false, // optional, defaults to true
          sidebarDepth: 1,    // optional, defaults to 1
          children: [
            {
              title: 'FSPIOP API',
              collapsable: true,
              sidebarDepth: 4,
              children: [
                {
                  title: 'Overview',
                  path: 'api/fspiop/',
                },
                {
                  title: 'API Definitions',
                  collapsable: false,
                  children: [
                    {
                      title: 'v1.1 (Current)',
                      path: 'api/fspiop/v1.1/api-definition'
                    },
                    {
                      title: 'Older versions',
                      children: [
                        ['api/fspiop/v1.0/api-definition', 'v1.0'],
                      ]
                    }
                  ]
                },
                {
                  title: 'Logical Data Model',
                  path: 'api/fspiop/logical-data-model',
                  collapsable: true
                },
                {
                  title: 'Generic Transaction Patterns',
                  path: 'api/fspiop/generic-transaction-patterns',
                  collapsable: true
                },
                {
                  title: 'Use Cases',
                  path: 'api/fspiop/use-cases'
                },
                {
                  title: 'JSON Binding Rules',
                  path: 'api/fspiop/json-binding-rules'
                },
                {
                  title: 'Scheme Rules',
                  path: 'api/fspiop/scheme-rules',
                },
                {
                  title: 'PKI Best Practices',
                  path: 'api/fspiop/pki-best-practices',
                },
                {
                  title: 'Signature (v1.1)',
                  path: 'api/fspiop/v1.1/signature',
                },
                {
                  title: 'Encryption (v1.1)',
                  path: 'api/fspiop/v1.1/encryption',
                },
                {
                  title: 'Glossary',
                  path: 'api/fspiop/glossary',
                },
              ]
            },
            {
              title: 'ISO-20022 API',
              collapsable: true,
              sidebarDepth: 4,
              children: [
                {
                  title: 'Overview',
                  path: 'api/iso20022/',
                },]
            },
            {
              title: 'Administration API',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: 'Overview',
                  path: 'api/administration/'
                },
                {
                  title: 'Central Ledger API',
                  path: 'api/administration/central-ledger-api',
                },
              ]
            },
            {
              title: 'Settlement API',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                ['api/settlement/', 'Overview'],
              ]
            },
            {
              title: 'Thirdparty API',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: 'Overview',
                  path: 'api/thirdparty/',
                },
                {
                  title: 'Transaction Patterns',
                  collapsable: true,
                  children: [
                    {
                      title: 'Transaction Patterns Linking',
                      path: 'api/thirdparty/transaction-patterns-linking'
                    },
                    {
                      title: 'Transaction Patterns Transfer',
                      path: 'api/thirdparty/transaction-patterns-transfer'
                    }
                  ]
                },
                {
                  title: 'Data Models',
                  path: 'api/thirdparty/data-models',
                  collapsable: true
                },
              ]
            },
            {
              title: 'Misc',
              collapsable: true,
              children: [
                ['api/fspiop/glossary', 'Glossary'],
                ['api/license', 'License'],
              ],
            }
          ]
        },
        {
          title: 'Mojaloop Hub Operations',
          collapsable: true, // optional, defaults to true
          sidebarDepth: 1,    // optional, defaults to 1
          children: [
            {
              title: 'Bounded Contexts',
              // path: 'reference-architecture/boundedContexts/',      // optional, link of the title, which should be an absolute path and must exist
              //collapsable: false,
              initialOpenGroupIndex: -1,
              children: [
                '',
                'business-operations-framework/SecurityBC',
                'business-operations-framework/Microfrontend-JAMStack',
                'business-operations-framework/ReportingBC',
                'business-operations-framework/ReportDeveloperGuide',
                {
                  title: "Settlement Ops Implementation",
                  path: 'business-operations-framework/SettlementBC'
                }
              ]
            },
            {
              title: 'Mojaloop Connection Manager (MCM)',
              children: [
                'business-operations-framework/MCMGuideforHubOperator',
              ]
            }
          ]
        }
      ],
      '/product/': [
        {
          title: 'Mojaloop Features',
          collapsable: false,
          sidebarDepth: 3,
          children: [
            ['features/ml-feature-list', 'About Mojaloop'],
            ['features/use-cases', 'Use Cases'],
            ['features/transaction', 'Transactions'],
            ['features/risk', 'Risk Management'],
            ['features/connectivity', 'Onboarding DFSPs'],
            ['features/product', 'Portals and Operational Features'],
            ['features/tariffs', 'Fees and Tariffs'],
            ['features/performance', 'Performance'],
            ['features/deployment', 'Deploying Mojaloop'],
            ['features/security', 'Mojaloop Security'],
            ['features/dfsp-infrastructure-security', 'DFSP Infrastructure Security'],
            ['features/engineering', 'Engineering Principles'],
            ['features/invariants', 'Invariants'],
            ['features/development', 'Continuous Development']]
        }
      ],
      '/fr/product/': [
        {
          title: 'Mojaloop Features',
          collapsable: false,
          sidebarDepth: 3,
          children: [
            ['features/ml-feature-list', 'About Mojaloop'],
            ['features/use-cases', 'Use Cases'],
            ['features/transaction', 'Transactions'],
            ['features/risk', 'Risk Management'],
            ['features/connectivity', 'Onboarding DFSPs'],
            ['features/product', 'Portals and Operational Features'],
            ['features/tariffs', 'Fees and Tariffs'],
            ['features/performance', 'Performance'],
            ['features/deployment', 'Deploying Mojaloop'],
            ['features/security', 'Mojaloop Security'],
            ['features/engineering', 'Engineering Principles'],
            ['features/invariants', 'Invariants'],
            ['features/development', 'Continuous Development']]
        }
      ],
      '/fr/adoption/': [
        {
          title: 'Guide du Schéma',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['Scheme/platform-operating-guideline', 'Modèle de Directive Opérationnelle de la Plateforme'],
            ['Scheme/scheme-business-rules', 'Modèle de Règles Commerciales du Schéma'],
            ['Scheme/scheme-key-choices', 'Choix Clés du Schéma'],
            ['Scheme/scheme-participation-agreement', 'Modèle d\'Accord de Participation au Schéma'],
            ['Scheme/scheme-uniform-glossary', 'Modèle de Glossaire Uniforme'],
          ]
        },
        {
          title: 'Guide des Opérations du Hub',
          collapsable: false,
          sidebarDepth: 1,
          children: [
            {
              title: 'Guide des Opérations Techniques',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                'HubOperations/TechOps/tech-ops-introduction',
                'HubOperations/TechOps/incident-management',
                'HubOperations/TechOps/problem-management',
                'HubOperations/TechOps/change-management',
                'HubOperations/TechOps/release-management',
                'HubOperations/TechOps/defect-triage',
                'HubOperations/TechOps/key-terms-kpis',
                'HubOperations/TechOps/incident-management-escalation-matrix',
                'HubOperations/TechOps/service-level-agreements'
              ]
            },
            {
              title: 'Guide de Gestion des Règlements',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                'HubOperations/Settlement/settlement-management-introduction',
                'HubOperations/Settlement/settlement-basic-concepts',
                'HubOperations/Settlement/ledgers-in-the-hub',
              ]
            },
            {
              title: 'Guide du Portail Finance v2',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                'HubOperations/Portalv2/busops-portal-introduction',
                'HubOperations/Portalv2/settlement-business-process',
                'HubOperations/Portalv2/accessing-the-portal',
                'HubOperations/Portalv2/managing-windows',
                'HubOperations/Portalv2/settling',
                'HubOperations/Portalv2/checking-settlement-details',
                'HubOperations/Portalv2/monitoring-dfsp-financial-details',
                'HubOperations/Portalv2/enabling-disabling-transactions',
                'HubOperations/Portalv2/recording-funds-in-out',
                'HubOperations/Portalv2/updating-ndc',
                'HubOperations/Portalv2/searching-for-transfer-data'
              ]
            },
            {
              title: 'Contrôle d\'Accès Basé sur les Rôles',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                'HubOperations/RBAC/Role-based-access-control'
              ]
            },
            {
              title: 'Guide d\'Intégration pour l\'Opérateur du Hub',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                'HubOperations/Onboarding/onboarding-introduction',
                'HubOperations/Onboarding/business-onboarding',
                'HubOperations/Onboarding/technical-onboarding',
              ]
            }
          ]
        }
      ],
      '/fr/technical/': [
        {
          title: 'Aperçu technique de Mojaloop',
          collapsable: false,
          sidebarDepth: 1,
          children: [
            {
              title: "Guide de déploiement",
              // path: 'technical/deployment-guide/readme',
              collapsible: true,
              sidebarDepth: 2,
              children: [
                ['technical/deployment-guide/', 'Déploiement de Mojaloop'],
                'technical/deployment-guide/deployment-troubleshooting',
                'technical/deployment-guide/upgrade-strategy-guide',
                'technical/deployment-guide/mojaloop-repository-update-guide'
              ]
            },
            {
              title: "Mojaloop Hub",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                ['technical/overview/', 'Aperçu des composants Mojaloop'],
                'technical/overview/components-PI14',
                'technical/overview/components-PI12',
                'technical/overview/components-PI11',
                'technical/overview/components-PI8',
                'technical/overview/components-PI7',
                'technical/overview/components-PI6',
                'technical/overview/components-PI5',
                ['technical/overview/components-PI3', 'Vue d\'ensemble PI3']
              ]
            },
            {
              title: "Versions Mojaloop",
              path: "technical/releases"
            },
            {
              title: "Service de recherche de comptes",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                ['technical/account-lookup-service/', 'Aperçu'],
                ['technical/account-lookup-service/als-get-participants', 'GET — Participants'],
                'technical/account-lookup-service/als-post-participants',
                'technical/account-lookup-service/als-post-participants-batch',
                'technical/account-lookup-service/als-del-participants',
                ['technical/account-lookup-service/als-get-parties', 'GET — Parties'],
              ]
            },
            {
              title: "Service de devis",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                ['technical/quoting-service/', 'Service de devis'],
                'technical/quoting-service/qs-get-quotes',
                'technical/quoting-service/qs-post-quotes',
                'technical/quoting-service/qs-get-bulk-quotes',
                'technical/quoting-service/qs-post-bulk-quotes'
              ]
            },
            {
              title: "Grand livre central",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: "Aperçu",
                  path: "technical/central-ledger/"
                },
                {
                  title: "Opérations d'administration",
                  collapsable: true,
                  children: [
                    {
                      title: "Aperçu",
                      path: "technical/central-ledger/admin-operations/",
                    },
                    {
                      title: "POST Limite de participant",
                      path: "technical/central-ledger/admin-operations/1.0.0-post-participant-position-limit"
                    },
                    {
                      title: "GET Détails de la limite de participant",
                      path: "technical/central-ledger/admin-operations/1.1.0-get-participant-limit-details"
                    },
                    {
                      title: "GET Limites de tous les participants",
                      path: "technical/central-ledger/admin-operations/1.0.0-get-limits-for-all-participants"
                    },
                    {
                      title: "POST Limites de participant",
                      path: "technical/central-ledger/admin-operations/1.1.0-post-participant-limits"
                    },
                    {
                      title: "GET Statut du transfert",
                      path: "technical/central-ledger/admin-operations/1.1.5-get-transfer-status"
                    },
                    {
                      title: "POST Callback du participant",
                      path: "technical/central-ledger/admin-operations/3.1.0-post-participant-callback-details"
                    },
                    {
                      title: "GET Callback du participant",
                      path: "technical/central-ledger/admin-operations/3.1.0-get-participant-callback-details"
                    },
                    {
                      title: "GET Position du participant",
                      path: "technical/central-ledger/admin-operations/4.1.0-get-participant-position-details"
                    },
                    {
                      title: "GET Positions de tous les participants",
                      path: "technical/central-ledger/admin-operations/4.2.0-get-positions-of-all-participants"
                    }
                  ]
                },
                {
                  title: "Opérations de transferts",
                  collapsable: true,
                  children: [
                    {
                      title: "Aperçu",
                      path: "technical/central-ledger/transfers/"
                    },
                    {
                      title: "Gestionnaire de préparation",
                      collapsable: true,
                      children: [
                        {
                          title: "Aperçu",
                          path: "technical/central-ledger/transfers/1.1.0-prepare-transfer-request"
                        },
                        {
                          title: "Consommation du gestionnaire de préparation",
                          path: "technical/central-ledger/transfers/1.1.1.a-prepare-handler-consume"
                        }
                      ]
                    },
                    {
                      title: "Gestionnaire de position de préparation",
                      path: "technical/central-ledger/transfers/1.3.0-position-handler-consume"
                    },
                    {
                      title: "Gestionnaire de position de préparation v1.1",
                      collapsable: true,
                      children: [
                        {
                          title: "Aperçu",
                          path: "technical/central-ledger/transfers/1.3.0-position-handler-consume-v1.1"
                        },
                        {
                          title: "Gestionnaire de position de préparation",
                          path: "technical/central-ledger/transfers/1.3.1-prepare-position-handler-consume"
                        },
                        {
                          title: "Consommation du gestionnaire de position",
                          path: "technical/central-ledger/transfers/1.1.2.a-position-handler-consume"
                        }
                      ]
                    },
                    {
                      title: "Gestionnaire de clôture",
                      path: "technical/central-ledger/transfers/2.1.0-fulfil-transfer-request"
                    },
                    {
                      title: "Gestionnaire de clôture v1.1",
                      collapsable: true,
                      children: [
                        {
                          title: "Aperçu",
                          path: "technical/central-ledger/transfers/2.1.0-fulfil-transfer-request-v1.1"
                        },
                        {
                          title: "Consommation du gestionnaire de clôture",
                          path: "technical/central-ledger/transfers/2.1.1-fulfil-handler-consume"
                        },
                        {
                          title: "Consommation du gestionnaire de clôture v1.1",
                          path: "technical/central-ledger/transfers/2.1.1-fulfil-handler-consume-v1.1"
                        }
                      ]
                    },
                    {
                      title: "Gestionnaire de position de clôture",
                      collapsable: true,
                      children: [
                        {
                          title: "Aperçu",
                          path: "technical/central-ledger/transfers/1.3.0-position-handler-consume"
                        },
                        {
                          title: "Gestionnaire de position de clôture",
                          path: "technical/central-ledger/transfers/1.3.2-fulfil-position-handler-consume"
                        },
                        {
                          title: "Gestionnaire de position de clôture v1.1",
                          path: "technical/central-ledger/transfers/1.3.2-fulfil-position-handler-consume-v1.1"
                        }
                      ]
                    },
                    {
                      title: "Transfert rejeté lors de la clôture",
                      collapsable: true,
                      children: [
                        {
                          title: "Aperçu",
                          path: "technical/central-ledger/transfers/2.2.0-fulfil-reject-transfer"
                        },
                        {
                          title: "Transfert rejeté (a)",
                          path: "technical/central-ledger/transfers/2.2.0.a-fulfil-abort-transfer"
                        },
                        {
                          title: "Gestionnaire de clôture (Rejet-Abandon)",
                          path: "technical/central-ledger/transfers/2.2.1-fulfil-reject-handler"
                        }
                      ]
                    },
                    {
                      title: "Transfert rejeté lors de la clôture v1.1",
                      collapsable: true,
                      children: [
                        {
                          title: "Aperçu",
                          path: "technical/central-ledger/transfers/2.2.0-fulfil-reject-transfer-v1.1"
                        },
                        {
                          title: "Transfert rejeté (a) v1.1",
                          path: "technical/central-ledger/transfers/2.2.0.a-fulfil-abort-transfer-v1.1"
                        },
                        {
                          title: "Gestionnaire de clôture (Rejet-Abandon) v1.1",
                          path: "technical/central-ledger/transfers/2.2.1-fulfil-reject-handler-v1.1"
                        }
                      ]
                    },
                    {
                      title: "Notifications",
                      collapsable: true,
                      children: [
                        {
                          title: "Notification au participant (a)",
                          path: "technical/central-ledger/transfers/1.1.4.a-send-notification-to-participant"
                        },
                        {
                          title: "Notification au participant (a) - v1.1",
                          path: "technical/central-ledger/transfers/1.1.4.a-send-notification-to-participant-v1.1"
                        },
                        {
                          title: "Notification au participant (b)",
                          path: "technical/central-ledger/transfers/1.1.4.b-send-notification-to-participant"
                        }
                      ]
                    },
                    {
                      title: "Rejet/Abandon",
                      collapsable: true,
                      children: [
                        {
                          title: "Gestionnaire d'abandon de position",
                          path: "technical/central-ledger/transfers/1.3.3-abort-position-handler-consume"
                        }
                      ]
                    },
                    {
                      title: "Expiration",
                      collapsable: true,
                      children: [
                        {
                          title: "Expiration du transfert",
                          path: "technical/central-ledger/transfers/2.3.0-transfer-timeout"
                        },
                        {
                          title: "Consommation du gestionnaire d'expiration",
                          path: "technical/central-ledger/transfers/2.3.1-timeout-handler-consume"
                        }
                      ]
                    },
                  ]
                },
                {
                  title: "Opérations de transfert FX",
                  collapsable: true,
                  children: [
                    {
                      title: "Aperçu",
                      path: "central-fx-transfers/transfers/"
                    },
                    {
                      title: "Gestionnaire de préparation FX",
                      collapsable: true,
                      children: [
                        {
                          title: "Aperçu",
                          path: "central-fx-transfers/transfers/1.1.0-fx-prepare-transfer-request"
                        },
                        {
                          title: "Consommation du gestionnaire de préparation FX",
                          path: "central-fx-transfers/transfers/1.1.1.a-fx-prepare-handler-consume"
                        }
                      ]
                    },
                    {
                      title: "Gestionnaire de position FX",
                      path: "central-fx-transfers/transfers/1.1.2.a-fx-position-handler-consume"
                    },
                    {
                      title: "Gestionnaire de clôture FX",
                      path: "central-fx-transfers/transfers/2.1.0-fx-fulfil-transfer-request"
                    },
                    {
                      title: "Processus de notifications",
                      path: "central-fx-transfers/transfers/1.1.4.a-send-notification-to-participant-v2.0"
                    },
                    {
                      title: "Rejet/Abandon",
                      path: "central-fx-transfers/transfers/2.2.0-fx-fulfil-reject-transfer"
                    }
                  ]
                },
                {
                  title: "Opérations de transferts groupés",
                  collapsable: true,
                  children: [
                    {
                      title: "Aperçu",
                      path: "technical/central-bulk-transfers/"
                    },
                    {
                      title: "Préparation groupée",
                      collapsable: true,
                      children: [
                        {
                          title: "Aperçu",
                          path: "technical/central-bulk-transfers/transfers/1.1.0-bulk-prepare-transfer-request-overview"
                        },
                        {
                          title: "Gestionnaire de préparation groupée",
                          path: "technical/central-bulk-transfers/transfers/1.1.1-bulk-prepare-handler-consume"
                        }
                      ]
                    },
                    {
                      title: "Gestionnaire de préparation",
                      collapsable: true,
                      path: "technical/central-bulk-transfers/transfers/1.2.1-prepare-handler-consume-for-bulk"
                    },
                    {
                      title: "Gestionnaire de position",
                      collapsable: true,
                      children: [
                        {
                          title: "Aperçu",
                          path: "technical/central-bulk-transfers/transfers/1.3.0-position-handler-consume-overview"
                        },
                        {
                          title: "Consommation du gestionnaire de position de préparation",
                          path: "technical/central-bulk-transfers/transfers/1.3.1-prepare-position-handler-consume"
                        },
                        {
                          title: "Consommation du gestionnaire de position de clôture",
                          path: "technical/central-bulk-transfers/transfers/2.3.1-fulfil-position-handler-consume"
                        },
                        {
                          title: "Consommation du gestionnaire d'abandon de position de clôture",
                          path: "technical/central-bulk-transfers/transfers/2.3.2-position-consume-abort"
                        }
                      ]
                    },
                    {
                      title: "Gestionnaire de clôture groupée",
                      collapsable: true,
                      children: [
                        {
                          title: "Aperçu",
                          path: "technical/central-bulk-transfers/transfers/2.1.0-bulk-fulfil-transfer-request-overview"
                        },
                        {
                          title: "Consommation du gestionnaire de clôture groupée",
                          path: "technical/central-bulk-transfers/transfers/2.1.1-bulk-fulfil-handler-consume"
                        },
                        {
                          title: "Gestionnaire de clôture - Confirmation",
                          path: "technical/central-bulk-transfers/transfers/2.2.1-fulfil-commit-for-bulk"
                        },
                        {
                          title: "Gestionnaire de clôture - Rejet/Abandon",
                          path: "technical/central-bulk-transfers/transfers/2.2.2-fulfil-abort-for-bulk"
                        }
                      ]
                    },
                    {
                      title: "Gestionnaire de traitement groupé",
                      path: "technical/central-bulk-transfers/transfers/1.4.1-bulk-processing-handler"
                    },
                    {
                      title: "Notifications",
                      collapsable: true,
                      children: [
                        {
                          title: "Notification au participant (a)",
                          path: "technical/central-ledger/transfers/1.1.4.a-send-notification-to-participant"
                        },
                        {
                          title: "Notification au participant (b)",
                          path: "technical/central-ledger/transfers/1.1.4.b-send-notification-to-participant"
                        }
                      ]
                    },
                    {
                      title: "Expiration",
                      collapsable: true,
                      children: [
                        {
                          title: "Aperçu",
                          path: "technical/central-bulk-transfers/transfers/3.1.0-transfer-timeout-overview-for-bulk"
                        },
                        {
                          title: "Consommation du gestionnaire d'expiration",
                          path: "technical/central-bulk-transfers/transfers/3.1.1-transfer-timeout-handler-consume"
                        }
                      ]
                    },
                    {
                      title: "Aperçu sur l'abandon groupé",
                      path: "technical/central-bulk-transfers/transfers/4.1.0-transfer-abort-overview-for-bulk"
                    },
                    {
                      title: "Aperçu sur la récupération du transfert groupé",
                      path: "technical/central-bulk-transfers/transfers/5.1.0-transfer-get-overview-for-bulk"
                    }
                  ]
                }
              ]
            },
            {
              // TODO: Placeholder and temporary link for this section until it can be migrated from legacy docs.
              title: 'Services de règlement central',
              path: 'https://docs.mojaloop.io/legacy/mojaloop-technical-overview/central-settlements/'
            },
            {
              title: "Service des demandes de transaction",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: "Aperçu",
                  path: "technical/transaction-requests-service/"
                },
                {
                  title: "GET Demandes de transaction",
                  path: "technical/transaction-requests-service/transaction-requests-get"
                },
                {
                  title: "POST Demandes de transaction",
                  path: "technical/transaction-requests-service/transaction-requests-post"
                },
                {
                  title: "Autorisations",
                  path: "technical/transaction-requests-service/authorizations"
                }
              ]
            },
            {
              title: "Service de traitement des événements centraux",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: "Aperçu",
                  path: "technical/central-event-processor/"
                },
                {
                  title: "Gestionnaire d'événements (Placeholder)",
                  path: "technical/central-event-processor/event-handler-placeholder"
                },
                {
                  title: "Gestionnaire de notification pour les rejets",
                  path: "technical/central-event-processor/notification-handler-for-rejections"
                },
                {
                  title: "Validation de signature",
                  path: "technical/central-event-processor/signature-validation"
                }
              ]
            },
            {
              title: "Cadre d'événements",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: "Aperçu",
                  path: "technical/event-framework/"
                },
                {
                  title: "Processeur de flux d'événements",
                  path: "technical/event-stream-processor/"
                }
              ]
            },
            {
              title: "Gestion de la sécurité & des vulnérabilités",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: "Aperçu de la sécurité",
                  path: "technical/security/security-overview"
                },
                {
                  title: "Gestion des vulnérabilités des dépendances",
                  path: "technical/security/dependency-vulnerability-management"
                }
              ]
            },
            {
              title: "Adaptateur SDK Scheme",
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: "Aperçu",
                  path: "technical/sdk-scheme-adapter/"
                },
                {
                  title: "Modèles de flux d'intégration",
                  path: "technical/sdk-scheme-adapter/IntegrationFlowPatterns"
                },
                {
                  title: "Request To Pay - support",
                  path: "technical/sdk-scheme-adapter/RequestToPay"
                },
                {
                  title: "Modèles de flux d'intégration groupée",
                  path: "technical/sdk-scheme-adapter/IntegrationBulkFlowPatterns"
                },
                {
                  title: "Tests d'utilisation",
                  path: "technical/sdk-scheme-adapter/usage/"
                },
                {
                  title: "Support pour les transferts groupés",
                  collapsable: true,
                  sidebarDepth: 2,
                  children: [
                    {
                      title: "Aperçu",
                      path: "technical/sdk-scheme-adapter/BulkEnhancements/"
                    },
                    {
                      title: "API",
                      path: "technical/sdk-scheme-adapter/BulkEnhancements/SDKBulk-API-Design"
                    }, {
                      title: "Conception DDD & Event Sourcing",
                      path: "technical/sdk-scheme-adapter/BulkEnhancements/SDKBulk-EventSourcing-Design"
                    }, {
                      title: "Tests",
                      path: "technical/sdk-scheme-adapter/BulkEnhancements/SDKBulk-Tests"
                    }
                  ]
                }
              ]
            },
            {
              title: "ML Testing Toolkit",
              collapsable: true,
              children: [
                {
                  title: "Aperçu",
                  path: "technical/ml-testing-toolkit/"
                }
              ]
            }
          ]
        },
        {
          title: 'Architecture de référence',
          // path: './HubOperations/TechOps/tech-ops-introduction',
          collapsable: true, // optional, defaults to true
          sidebarDepth: 1,    // optional, defaults to 1
          children: [
            {
              title: 'Contextes délimités',
              // path: 'reference-architecture/boundedContexts/',      // optional, link of the title, which should be an absolute path and must exist
              //collapsable: false,
              initialOpenGroupIndex: -1,
              children: [
                {
                  title: 'Termes communs & conventions',
                  path: 'reference-architecture/boundedContexts/commonTermsConventions/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Recherche & découverte de compte',
                  path: 'reference-architecture/boundedContexts/accountLookupAndDiscovery/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Comptes & soldes',
                  path: 'reference-architecture/boundedContexts/accountsAndBalances/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Cotation/Accords',
                  path: 'reference-architecture/boundedContexts/quotingAgreement/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Audit',
                  path: 'reference-architecture/boundedContexts/auditing/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'API FSP Interop',
                  path: 'reference-architecture/boundedContexts/fspInteropApi/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Journalisation',
                  path: 'reference-architecture/boundedContexts/logging/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Notifications et alertes',
                  path: 'reference-architecture/boundedContexts/notificationsAndAlerts/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Participant Lifecycle Management',
                  path: 'reference-architecture/boundedContexts/participantLifecycleManagement/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                //{
                //  title: 'Supervision de la plateforme',
                //  path: '/boundedContexts/platformMonitoring/',      // optional, link of the title, which should be an absolute path and must exist
                // children: [ /* ... */ ],
                //},
                {
                  title: 'BC Reporting',
                  path: 'reference-architecture/boundedContexts/reporting/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Scheduling BC',
                  path: 'reference-architecture/boundedContexts/scheduling/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'BC Security',
                  path: 'reference-architecture/boundedContexts/security/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Settlements BC',
                  path: 'reference-architecture/boundedContexts/settlements/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'BC Third Party API',
                  path: 'reference-architecture/boundedContexts/thirdPartyApi/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'BC Transferts',
                  path: 'reference-architecture/boundedContexts/transfers/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
              ],
            },
            {
              title: 'Liste des Interfaces Communes',
              path: 'reference-architecture/boundedContexts/commonInterfaces/',      // optional, link of the title, which should be an absolute path and must exist
              // children: [ /* ... */ ],
            },


            {
              title: 'Comment implémenter',
              path: 'reference-architecture/howToImplement/',      // optional, link of the title, which should be an absolute path and must exist
              // children: [ /* ... */ ],
            },
            {
              title: 'Glossaire',
              path: 'reference-architecture/glossary/',      // optional, link of the title, which should be an absolute path and must exist
              // children: [ /* ... */ ],
            },
            {
              title: 'Pour aller plus loin',
              path: 'reference-architecture/furtherReading/',      // optional, link of the title, which should be an absolute path and must exist
              // children: [ /* ... */ ],
            }
          ]
        },
        {
          title: 'APIs Mojaloop',
          collapsable: false, // optional, defaults to true
          sidebarDepth: 1,    // optional, defaults to 1
          children: [
            {
              title: 'API FSPIOP',
              collapsable: true,
              sidebarDepth: 4,
              children: [
                {
                  title: 'Aperçu',
                  path: 'api/fspiop/',
                },
                {
                  title: 'Définitions API',
                  collapsable: false,
                  children: [
                    {
                      title: 'v1.1 (Actuel)',
                      path: 'api/fspiop/v1.1/api-definition'
                    },
                    {
                      title: 'Versions précédentes',
                      children: [
                        ['api/fspiop/v1.0/api-definition', 'v1.0'],
                      ]
                    }
                  ]
                },
                {
                  title: 'Modèle de données logique',
                  path: 'api/fspiop/logical-data-model',
                  collapsable: true
                },
                {
                  title: 'Modèles de transactions génériques',
                  path: 'api/fspiop/generic-transaction-patterns',
                  collapsable: true
                },
                {
                  title: 'Cas d\'utilisation',
                  path: 'api/fspiop/use-cases'
                },
                {
                  title: 'Règles de liaison JSON',
                  path: 'api/fspiop/json-binding-rules'
                },
                {
                  title: 'Règles du schéma',
                  path: 'api/fspiop/scheme-rules',
                },
                {
                  title: 'Bonnes pratiques PKI',
                  path: 'api/fspiop/pki-best-practices',
                },
                {
                  title: 'Signature (v1.1)',
                  path: 'api/fspiop/v1.1/signature',
                },
                {
                  title: 'Chiffrement (v1.1)',
                  path: 'api/fspiop/v1.1/encryption',
                },
                {
                  title: 'Glossaire',
                  path: 'api/fspiop/glossary',
                },
              ]
            },
            {
              title: 'API d\'administration',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: 'Aperçu',
                  path: 'api/administration/'
                },
                {
                  title: 'API du grand livre central',
                  path: 'api/administration/central-ledger-api',
                },
              ]
            },
            {
              title: 'API de règlement',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                ['api/settlement/', 'Aperçu'],
              ]
            },
            {
              title: 'API tierce partie',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: 'Aperçu',
                  path: 'api/thirdparty/',
                },
                {
                  title: 'Modèles de transactions',
                  collapsable: true,
                  children: [
                    {
                      title: 'Modèle de transaction Linking',
                      path: 'api/thirdparty/transaction-patterns-linking'
                    },
                    {
                      title: 'Modèle de transaction Transfert',
                      path: 'api/thirdparty/transaction-patterns-transfer'
                    }
                  ]
                },
                {
                  title: 'Modèles de données',
                  path: 'api/thirdparty/data-models',
                  collapsable: true
                },
              ]
            },
            {
              title: 'Divers',
              collapsable: true,
              children: [
                ['api/fspiop/glossary', 'Glossaire'],
                ['api/license', 'Licence'],
              ],
            }
          ]
        },
        {
          title: 'Opérations du Hub Mojaloop',
          collapsable: true, // optional, defaults to true
          sidebarDepth: 1,    // optional, defaults to 1
          children: [
            {
              title: 'Contextes délimités',
              // path: 'reference-architecture/boundedContexts/',      // optional, link of the title, which should be an absolute path and must exist
              //collapsable: false,
              initialOpenGroupIndex: -1,
              children: [
                '',
                'business-operations-framework/SecurityBC',
                'business-operations-framework/Microfrontend-JAMStack',
                'business-operations-framework/ReportingBC',
                'business-operations-framework/ReportDeveloperGuide',
                {
                  title: "Implémentation des opérations de règlement",
                  path: 'business-operations-framework/SettlementBC'
                }
              ]
            }
          ]
        }
      ],
      '/fr/community/': [
        {
          title: 'Communauté',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['contributing/contributors-guide', 'Bienvenue dans la communauté'],
            ['mojaloop-roadmap', 'Feuille de route du produit'],
            ['mojaloop-publications', 'Publications Mojaloop']
          ]
        },
        {
          title: 'Contribution',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['contributing/contributors-guide', 'Guide du contributeur'],
            ['contributing/product-engineering-process', 'Processus d’ingénierie produit'],
            ['contributing/design-review', 'Revue technique et de code'],
            ['contributing/consequential-change-process', 'Processus de changement conséquent'],
            ['contributing/critical-change-process', 'Processus de changement critique'],
            ['contributing/new-contributor-checklist', 'Liste de contrôle du nouveau contributeur'],
            ['contributing/pr-guidance', 'Directives pour les pull requests'],
            ['contributing/triaging-bugs', 'Tri des bogues'],
            ['contributing/code-of-conduct', 'Code de conduite'],
            ['contributing/signing-the-cla', 'Signature de la CLA'],
            ['contributing/cvd', 'Divulgation des vulnérabilités de sécurité'],
          ]
        },
        {
          title: 'Standards',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['standards/guide', 'Nos standards'],
            ['standards/invariants', 'Invariants Mojaloop'],
            ['standards/versioning', 'Gestion des versions'],
            ['standards/creating-new-features', 'Création de nouvelles fonctionnalités'],
            ['standards/ai_policy', 'Politique sur l’usage responsable de l’IA'],
          ]
        },
        {
          title: 'Outils et technologies',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['tools/tools-and-technologies', 'Outils'],
            ['tools/pragmatic-rest', 'REST pragmatique'],
            ['tools/code-quality-metrics', 'Métriques de qualité du code'],
            ['tools/automated-testing', 'Tests automatisés'],
            ['tools/cybersecurity', 'Cybersécurité'],
          ]
        },
        {
          title: 'Documentation',
          collapsable: false,
          children: [
            ['documentation/standards', 'Standards'],
            ['documentation/api-documentation', 'Documentation API'],
            ['documentation/style-guide', 'Guide de style'],
          ]
        },
        {
          title: 'Archive',
          collapsable: false,
          sidebarDepth: 4,
          children: [
            {
              title: 'Archive des notes',
              collapsable: true,
              path: 'archive/notes/',
              children: [
                ['archive/notes/ccb-notes', 'Notes du CCB'],
                ['archive/notes/da-notes', 'Notes de réunion'],
                ['archive/notes/scrum-of-scrum-notes', 'Notes du Scrum'],
              ]
            },
            {
              title: 'Archive des docs de discussion',
              collapsable: true,
              path: 'archive/discussion-docs/',
              children: [
                {
                  title: 'PI 10',
                  collapsable: true,
                  children: [
                    ['archive/discussion-docs/performance-project', 'Projet performance'],
                    ['archive/discussion-docs/code-improvement', 'Projet amélioration du code'],
                    ['archive/discussion-docs/cross-border', 'Projet transfrontalier'],
                    ['archive/discussion-docs/psip-project', 'Projet PSIP'],
                  ]
                },
                {
                  title: 'PI 9',
                  collapsable: true,
                  children: [
                    ['archive/discussion-docs/versioning-draft-proposal', 'Proposition de versionnement (brouillon)'],
                  ]
                },
                {
                  title: 'PI 8',
                  collapsable: true,
                  children: [
                    ['archive/discussion-docs/cross-border-day-1', 'Notes réunion transfrontalier — jour 1'],
                    ['archive/discussion-docs/cross-border-day-2', 'Notes réunion transfrontalier — jour 2'],
                    ['archive/discussion-docs/iso-integration', 'Aperçu intégration ISO'],
                    ['archive/discussion-docs/mojaloop-decimal', 'Type décimal Mojaloop'],
                  ]
                },
                {
                  title: 'PI 7',
                  collapsable: true,
                  children: [
                    ['archive/discussion-docs/workbench', 'Fil de travail Lab / établi'],
                  ]
                }
              ]
            },
          ]
        }
      ],
      '/es/adoption/': [
        {
          title: 'Guía del esquema de pagos',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['Scheme/platform-operating-guideline', 'Plantilla de directriz de operación de la plataforma'],
            ['Scheme/scheme-business-rules', 'Plantilla de reglas de negocio del esquema de pagos'],
            ['Scheme/scheme-key-choices', 'Decisiones clave del esquema de pagos'],
            ['Scheme/scheme-participation-agreement', 'Plantilla de acuerdo de participación en el esquema de pagos'],
            ['Scheme/scheme-uniform-glossary', 'Plantilla de glosario uniforme'],
          ]
        },
        {
          title: 'Guía de operaciones del Hub',
          collapsable: false,
          sidebarDepth: 1,
          children: [
            {
              title: 'Guía de operaciones técnicas',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                'HubOperations/TechOps/tech-ops-introduction',
                'HubOperations/TechOps/incident-management',
                'HubOperations/TechOps/problem-management',
                'HubOperations/TechOps/change-management',
                'HubOperations/TechOps/release-management',
                'HubOperations/TechOps/defect-triage',
                'HubOperations/TechOps/key-terms-kpis',
                'HubOperations/TechOps/incident-management-escalation-matrix',
                'HubOperations/TechOps/service-level-agreements'
              ]
            },
            {
              title: 'Guía de gestión de la liquidación',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                'HubOperations/Settlement/settlement-management-introduction',
                'HubOperations/Settlement/settlement-basic-concepts',
                'HubOperations/Settlement/ledgers-in-the-hub',
              ]
            },
            {
              title: 'Guía del Finance Portal v2',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                'HubOperations/Portalv2/busops-portal-introduction',
                'HubOperations/Portalv2/settlement-business-process',
                'HubOperations/Portalv2/accessing-the-portal',
                'HubOperations/Portalv2/managing-windows',
                'HubOperations/Portalv2/settling',
                'HubOperations/Portalv2/checking-settlement-details',
                'HubOperations/Portalv2/monitoring-dfsp-financial-details',
                'HubOperations/Portalv2/enabling-disabling-transactions',
                'HubOperations/Portalv2/recording-funds-in-out',
                'HubOperations/Portalv2/updating-ndc',
                'HubOperations/Portalv2/searching-for-transfer-data'
              ]
            },
            {
              title: 'Control de acceso basado en roles',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                'HubOperations/RBAC/Role-based-access-control'
              ]
            },
            {
              title: 'Guía de incorporación para el Operador del Hub',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                'HubOperations/Onboarding/onboarding-introduction',
                'HubOperations/Onboarding/business-onboarding',
                'HubOperations/Onboarding/technical-onboarding',
              ]
            }
          ]
        }
      ],
      '/es/community/': [
        {
          title: 'Comunidad',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['contributing/contributors-guide', 'Bienvenido a la comunidad'],
            ['mojaloop-roadmap', 'Hoja de ruta del producto'],
            ['mojaloop-publications', 'Publicaciones de Mojaloop']
          ]
        },
        {
          title: 'Contribuir',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['contributing/contributors-guide', 'Guía del contribuyente'],
            ['contributing/product-engineering-process', 'Proceso de ingeniería de producto'],
            ['contributing/design-review', 'Revisión técnica y de código'],
            ['contributing/consequential-change-process', 'Proceso de cambios con consecuencias'],
            ['contributing/critical-change-process', 'Proceso de cambios críticos'],
            ['contributing/new-contributor-checklist', 'Lista de verificación para nuevos contribuyentes'],
            ['contributing/pr-guidance', 'Directrices para los pull requests'],
            ['contributing/code-of-conduct', 'Código de conducta'],
            ['contributing/signing-the-cla', 'Firmar el CLA'],
            ['contributing/cvd', 'Divulgación de vulnerabilidades de seguridad'],
          ]
        },
        {
          title: 'Estándares',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['standards/guide', 'Nuestros estándares'],
            ['standards/invariants', 'Invariantes de Mojaloop'],
            ['standards/versioning', 'Versionado'],
            ['standards/creating-new-features', 'Crear funcionalidades nuevas'],
            ['standards/triaging-bugs', 'Triaje de errores'],
            ['standards/ai_policy', 'Política de IA'],
          ]
        },
        {
          title: 'Herramientas y tecnologías',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['tools/tools-and-technologies', 'Herramientas'],
            ['tools/pragmatic-rest', 'Pragmatic Rest'],
            ['tools/code-quality-metrics', 'Métricas de calidad del código'],
            ['tools/automated-testing', 'Pruebas automatizadas'],
            ['tools/cybersecurity', 'Ciberseguridad'],
          ]
        },
        {
          title: 'Documentación',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['documentation/standards', 'Estándares'],
            ['documentation/api-documentation', 'Documentación de la API'],
            ['documentation/style-guide', 'Guía de estilo']
          ]
        },
        {
          title: 'Archivo',
          collapsable: false,
          sidebarDepth: 4,
          children: [
            {
              title: 'Archivo de notas',
              collapsable: true,
              path: 'archive/notes/',
              children: [
                ['archive/notes/ccb-notes', 'Notas del CCB'],
                ['archive/notes/da-notes', 'Notas de reuniones'],
                ['archive/notes/scrum-of-scrum-notes', 'Notas de scrum']
              ]
            },
            {
              title: 'Archivo de documentos de debate',
              collapsable: true,
              path: 'archive/discussion-docs/',
              children: [
                {
                  title: 'PI 10',
                  collapsable: true,
                  children: [
                    ['archive/discussion-docs/performance-project', 'Proyecto de rendimiento'],
                    ['archive/discussion-docs/code-improvement', 'Proyecto de mejora del código'],
                    ['archive/discussion-docs/cross-border', 'Proyecto transfronterizo'],
                    ['archive/discussion-docs/psip-project', 'Proyecto PSIP']
                  ]
                },
                {
                  title: 'PI 9',
                  collapsable: true,
                  children: [
                    ['archive/discussion-docs/versioning-draft-proposal', 'Propuesta preliminar de versionado'],
                  ]
                },
                {
                  title: 'PI 8',
                  collapsable: true,
                  children: [
                    ['archive/discussion-docs/cross-border-day-1', 'Notas de la reunión CB, día 1'],
                    ['archive/discussion-docs/cross-border-day-2', 'Notas de la reunión CB, día 2'],
                    ['archive/discussion-docs/iso-integration', 'Descripción general de la integración con ISO'],
                    ['archive/discussion-docs/mojaloop-decimal', 'Tipo decimal de Mojaloop']
                  ]
                },
                {
                  title: 'PI 7',
                  collapsable: true,
                  children: [
                    ['archive/discussion-docs/workbench', 'Workstream Workbench'],
                  ]
                }
              ]
            },
          ]
        }
      ],
      '/es/product/': [
        {
          title: 'Funcionalidades de Mojaloop',
          collapsable: false,
          sidebarDepth: 2,
          children: [
            ['features/ml-feature-list', 'Acerca de Mojaloop'],
            ['features/use-cases', 'Casos de uso'],
            ['features/transaction', 'Transacciones'],
            ['features/risk', 'Gestión de riesgos'],
            ['features/connectivity', 'Incorporación de DFSP'],
            ['features/product', 'Portales y funcionalidades operativas'],
            ['features/tariffs', 'Tarifas y reglas tarifarias'],
            ['features/performance', 'Rendimiento'],
            ['features/deployment', 'Despliegue de Mojaloop'],
            ['features/security', 'Seguridad de Mojaloop'],
            ['features/dfsp-infrastructure-security', 'Seguridad de la infraestructura del DFSP'],
            ['features/engineering', 'Principios de ingeniería'],
            ['features/invariants', 'Invariantes'],
            ['features/development', 'Desarrollo continuo']]
        }
      ],
      '/es/technical/': [
        {
          title: 'Descripción general de Mojaloop',
          collapsable: false,
          sidebarDepth: 1,
          children: [
            {
              title: 'Guía de despliegue',
              // path: 'technical/deployment-guide/readme',
              collapsible: true,
              sidebarDepth: 2,
              children: [
                ['technical/deployment-guide/', 'Despliegue de Mojaloop'],
                ['technical/deployment-guide/Production_Infrastructure_Guide', 'Guía de infraestructura de producción'],
                'technical/deployment-guide/deployment-troubleshooting',
                'technical/deployment-guide/upgrade-strategy-guide',
                'technical/deployment-guide/mojaloop-repository-update-guide'
              ]
            },
            {
              title: 'Mojaloop Hub',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                ['technical/overview/', 'Descripción general de los componentes de Mojaloop'],
                'technical/overview/components-PI14',
                'technical/overview/components-PI12',
                'technical/overview/components-PI11',
                'technical/overview/components-PI8',
                'technical/overview/components-PI7',
                'technical/overview/components-PI6',
                'technical/overview/components-PI5',
                'technical/overview/components-PI3'
              ]
            },
            {
              title: 'Trayecto de transferencia',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                ['technical/transfer-journey/', 'Descripción general'],
                ['technical/transfer-journey/discovery', 'Fase 1 · Exploración'],
                ['technical/transfer-journey/quote', 'Fase 2 · Cotización'],
                ['technical/transfer-journey/transfer-prepare', 'Fase 3 · Preparación de la transferencia'],
                ['technical/transfer-journey/transfer-fulfil', 'Fase 3 · Cumplir y comprometerse'],
                ['technical/transfer-journey/reference', 'Referencia']
              ]
            },
            {
              title: 'Novedades de Mojaloop',
              path: "technical/releases"
            },
            {
              title: 'Account Lookup Service (ALS)',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                ['technical/account-lookup-service/', 'Descripción general'],
                'technical/account-lookup-service/als-get-participants',
                'technical/account-lookup-service/als-post-participants',
                'technical/account-lookup-service/als-post-participants-batch',
                'technical/account-lookup-service/als-del-participants',
                'technical/account-lookup-service/als-get-parties',
              ]
            },
            {
              title: 'Servicio de cotizaciones',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                ['technical/quoting-service/', 'Descripción general'],
                'technical/quoting-service/qs-get-quotes',
                'technical/quoting-service/qs-post-quotes',
                'technical/quoting-service/qs-get-bulk-quotes',
                'technical/quoting-service/qs-post-bulk-quotes'
              ]
            },
            {
              title: 'Libro mayor central',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: 'Descripción general',
                  path: "technical/central-ledger/"
                },
                {
                  title: 'Operaciones administrativas',
                  collapsable: true,
                  children: [
                    {
                      title: 'Descripción general',
                      path: "technical/central-ledger/admin-operations/",
                    },
                    {
                      title: 'Límite de participantes en POST',
                      path: "technical/central-ledger/admin-operations/1.0.0-post-participant-position-limit"
                    },
                    {
                      title: 'Obtener detalles sobre el límite de participantes',
                      path: "technical/central-ledger/admin-operations/1.1.0-get-participant-limit-details"
                    },
                    {
                      title: 'Obtener todos los límites de los participantes',
                      path: "technical/central-ledger/admin-operations/1.0.0-get-limits-for-all-participants"
                    },
                    {
                      title: 'Límites de participantes en el programa POST',
                      path: "technical/central-ledger/admin-operations/1.1.0-post-participant-limits"
                    },
                    {
                      title: 'Consultar el estado de la transferencia de dinero',
                      path: "technical/central-ledger/admin-operations/1.1.5-get-transfer-status"
                    },
                    {
                      title: 'Devolución de llamada a los participantes de POST',
                      path: "technical/central-ledger/admin-operations/3.1.0-post-participant-callback-details"
                    },
                    {
                      title: 'Recuperar la llamada de retorno del participante',
                      path: "technical/central-ledger/admin-operations/3.1.0-get-participant-callback-details"
                    },
                    {
                      title: 'Obtener el puesto de participante',
                      path: "technical/central-ledger/admin-operations/4.1.0-get-participant-position-details"
                    },
                    {
                      title: 'Obtener las posiciones de todos los participantes',
                      path: "technical/central-ledger/admin-operations/4.2.0-get-positions-of-all-participants"
                    }
                  ]
                },
                {
                  title: 'Operaciones de transferencias',
                  collapsable: true,
                  children: [
                    {
                      title: 'Descripción general',
                      path: "technical/central-ledger/transfers/"
                    },
                    {
                      title: 'Preparar el controlador',
                      collapsable: true,
                      children: [
                        {
                          title: 'Descripción general',
                          path: "technical/central-ledger/transfers/1.1.0-prepare-transfer-request"
                        },
                        {
                          title: 'Preparar, gestionar, consumir',
                          path: "technical/central-ledger/transfers/1.1.1.a-prepare-handler-consume"
                        }
                      ]
                    },
                    {
                      title: 'Preparar el gestor de posiciones',
                      path: "technical/central-ledger/transfers/1.3.0-position-handler-consume"
                    },
                    {
                      title: 'Preparación del gestor de posiciones v1.1',
                      collapsable: true,
                      children: [
                        {
                          title: 'Descripción general',
                          path: "technical/central-ledger/transfers/1.3.0-position-handler-consume-v1.1"
                        },
                        {
                          title: 'Preparar el gestor de posiciones',
                          path: "technical/central-ledger/transfers/1.3.1-prepare-position-handler-consume"
                        },
                        {
                          title: 'Posición, Gestor, Consumo',
                          path: "technical/central-ledger/transfers/1.1.2.a-position-handler-consume"
                        }
                      ]
                    },
                    {
                      title: 'Gestor de cumplimiento de Fulfilment',
                      path: "technical/central-ledger/transfers/2.1.0-fulfil-transfer-request"
                    },
                    {
                      title: 'Fulfil Handler v1.1',
                      collapsable: true,
                      children: [
                        {
                          title: 'Descripción general',
                          path: "technical/central-ledger/transfers/2.1.0-fulfil-transfer-request-v1.1"
                        },
                        {
                          title: 'Fulfilment, Gestion, Consumption',
                          path: "technical/central-ledger/transfers/2.1.1-fulfil-handler-consume"
                        },
                        {
                          title: 'Fulfilment Handler Consume v1.1',
                          path: "technical/central-ledger/transfers/2.1.1-fulfil-handler-consume-v1.1"
                        }
                      ]
                    },
                    {
                      title: 'Gestor de cumplimiento de pedidos',
                      collapsable: true,
                      children: [
                        {
                          title: 'Descripción general',
                          path: "technical/central-ledger/transfers/1.3.0-position-handler-consume"
                        },
                        {
                          title: 'Gestor de cumplimiento de pedidos',
                          path: "technical/central-ledger/transfers/1.3.2-fulfil-position-handler-consume"
                        },
                        {
                          title: 'Fulfilment Position Handler v1.1',
                          path: "technical/central-ledger/transfers/1.3.2-fulfil-position-handler-consume-v1.1"
                        }
                      ]
                    },
                    {
                      title: 'Aceptar, rechazar, transferir',
                      collapsable: true,
                      children: [
                        {
                          title: 'Descripción general',
                          path: "technical/central-ledger/transfers/2.2.0-fulfil-reject-transfer"
                        },
                        {
                          title: 'Transferencia de «Aceptar» a «Rechazar» (a)',
                          path: "technical/central-ledger/transfers/2.2.0.a-fulfil-abort-transfer"
                        },
                        {
                          title: 'Fulfilment handler (Rechazo-Aborto)',
                          path: "technical/central-ledger/transfers/2.2.1-fulfil-reject-handler"
                        }
                      ]
                    },
                    {
                      title: 'Transferencia completada v1.1',
                      collapsable: true,
                      children: [
                        {
                          title: 'Descripción general',
                          path: "technical/central-ledger/transfers/2.2.0-fulfil-reject-transfer-v1.1"
                        },
                        {
                          title: 'Transferencia «Aceptar/Rechazar» (a) v1.1',
                          path: "technical/central-ledger/transfers/2.2.0.a-fulfil-abort-transfer-v1.1"
                        },
                        {
                          title: 'Gestor de cumplimiento (Rechazo-Aborto) v1.1',
                          path: "technical/central-ledger/transfers/2.2.1-fulfil-reject-handler-v1.1"
                        }
                      ]
                    },
                    {
                      title: 'Notificaciones',
                      collapsable: true,
                      children: [
                        {
                          title: 'Notificación al Participante (a)',
                          path: "technical/central-ledger/transfers/1.1.4.a-send-notification-to-participant"
                        },
                        {
                          title: 'Notificación al Participante (a) - v1.1',
                          path: "technical/central-ledger/transfers/1.1.4.a-send-notification-to-participant-v1.1"
                        },
                        {
                          title: 'Notificación al Participante (b)',
                          path: "technical/central-ledger/transfers/1.1.4.b-send-notification-to-participant"
                        }
                      ]
                    },
                    {
                      title: 'Rechazar/Cancelar',
                      collapsable: true,
                      children: [
                        {
                          title: 'Manejador de posición de interrupción',
                          path: "technical/central-ledger/transfers/1.3.3-abort-position-handler-consume"
                        }
                      ]
                    },
                    {
                      title: 'Tiempo de espera',
                      collapsable: true,
                      children: [
                        {
                          title: 'Tiempo de espera de la transferencia de datos',
                          path: "technical/central-ledger/transfers/2.3.0-transfer-timeout"
                        },
                        {
                          title: 'Consumo del controlador de tiempo de espera',
                          path: "technical/central-ledger/transfers/2.3.1-timeout-handler-consume"
                        }
                      ]
                    },
                  ]
                },
                {
                  title: 'Operaciones de transferencia de divisas',
                  collapsable: true,
                  children: [
                    {
                      title: 'Descripción general',
                      path: "central-fx-transfers/transfers/"
                    },
                    {
                      title: 'Manejador de preparación de FX',
                      collapsable: true,
                      children: [
                        {
                          title: 'Descripción general',
                          path: "central-fx-transfers/transfers/1.1.0-fx-prepare-transfer-request"
                        },
                        {
                          title: 'FX: Preparar, Gestionar, Consumir',
                          path: "central-fx-transfers/transfers/1.1.1.a-fx-prepare-handler-consume"
                        }
                      ]
                    },
                    {
                      title: 'Gestor de posiciones de divisas FX',
                      path: "central-fx-transfers/transfers/1.1.2.a-fx-position-handler-consume"
                    },
                    {
                      title: 'Gestor de Fulfilment de FX',
                      path: "central-fx-transfers/transfers/2.1.0-fx-fulfil-transfer-request"
                    },
                    {
                      title: 'Proceso de notificaciones',
                      path: "central-fx-transfers/transfers/1.1.4.a-send-notification-to-participant-v2.0"
                    },
                    {
                      title: 'Rechazar/Cancelar',
                      path: "central-fx-transfers/transfers/2.2.0-fx-fulfil-reject-transfer"
                    }
                  ]
                },
                {
                  title: 'Operaciones de transferencias a granel',
                  collapsable: true,
                  children: [
                    {
                      title: 'Descripción general',
                      path: "technical/central-bulk-transfers/"
                    },
                    {
                      title: 'Preparación masiva',
                      collapsable: true,
                      children: [
                        {
                          title: 'Descripción general',
                          path: "technical/central-bulk-transfers/transfers/1.1.0-bulk-prepare-transfer-request-overview"
                        },
                        {
                          title: 'Manejador de preparación masiva',
                          path: "technical/central-bulk-transfers/transfers/1.1.1-bulk-prepare-handler-consume"
                        }
                      ]
                    },
                    {
                      title: 'Preparar el controlador',
                      collapsable: true,
                      path: "technical/central-bulk-transfers/transfers/1.2.1-prepare-handler-consume-for-bulk"
                    },
                    {
                      title: 'Responsable de puestos',
                      collapsable: true,
                      children: [
                        {
                          title: 'Descripción general',
                          path: "technical/central-bulk-transfers/transfers/1.3.0-position-handler-consume-overview"
                        },
                        {
                          title: 'Preparar, gestionar la posición, consumir',
                          path: "technical/central-bulk-transfers/transfers/1.3.1-prepare-position-handler-consume"
                        },
                        {
                          title: 'Fulfilment, Gestion, Consumption',
                          path: "technical/central-bulk-transfers/transfers/2.3.1-fulfil-position-handler-consume"
                        },
                        {
                          title: 'Fulfilment, Abort, Position, Gestor, Consumption',
                          path: "technical/central-bulk-transfers/transfers/2.3.2-position-consume-abort"
                        }
                      ]
                    },
                    {
                      title: 'Gestor de Fulfilment masivo',
                      collapsable: true,
                      children: [
                        {
                          title: 'Descripción general',
                          path: "technical/central-bulk-transfers/transfers/2.1.0-bulk-fulfil-transfer-request-overview"
                        },
                        {
                          title: 'Fulfilment de pedidos masivos, tramitación y consumo',
                          path: "technical/central-bulk-transfers/transfers/2.1.1-bulk-fulfil-handler-consume"
                        },
                        {
                          title: 'Manejador de cumplimiento - Confirmación',
                          path: "technical/central-bulk-transfers/transfers/2.2.1-fulfil-commit-for-bulk"
                        },
                        {
                          title: 'Fulfilment handler - Rechazar/Cancelar',
                          path: "technical/central-bulk-transfers/transfers/2.2.2-fulfil-abort-for-bulk"
                        }
                      ]
                    },
                    {
                      title: 'Manejador de procesamiento masivo',
                      path: "technical/central-bulk-transfers/transfers/1.4.1-bulk-processing-handler"
                    },
                    {
                      title: 'Notificaciones',
                      collapsable: true,
                      children: [
                        {
                          title: 'Notificación al Participante (a)',
                          path: "technical/central-ledger/transfers/1.1.4.a-send-notification-to-participant"
                        },
                        {
                          title: 'Notificación al Participante (b)',
                          path: "technical/central-ledger/transfers/1.1.4.b-send-notification-to-participant"
                        }
                      ]
                    },
                    {
                      title: 'Tiempo de espera',
                      collapsable: true,
                      children: [
                        {
                          title: 'Descripción general',
                          path: "technical/central-bulk-transfers/transfers/3.1.0-transfer-timeout-overview-for-bulk"
                        },
                        {
                          title: 'Consumo del controlador de tiempo de espera',
                          path: "technical/central-bulk-transfers/transfers/3.1.1-transfer-timeout-handler-consume"
                        }
                      ]
                    },
                    {
                      title: 'Descripción general de la cancelación masiva',
                      path: "technical/central-bulk-transfers/transfers/4.1.0-transfer-abort-overview-for-bulk"
                    },
                    {
                      title: 'Consulte la descripción general de la transferencia masiva',
                      path: "technical/central-bulk-transfers/transfers/5.1.0-transfer-get-overview-for-bulk"
                    }
                  ]
                }
              ]
            },
            {
              // TODO: Placeholder and temporary link for this section until it can be migrated from legacy docs.
              title: 'Servicios Centrales de Liquidación',
              path: 'https://docs.mojaloop.io/legacy/mojaloop-technical-overview/central-settlements/'
            },
            {
              title: 'Servicio de solicitudes de transacciones',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: 'Descripción general',
                  path: "technical/transaction-requests-service/"
                },
                {
                  title: 'Solicitudes de transacciones GET',
                  path: "technical/transaction-requests-service/transaction-requests-get"
                },
                {
                  title: 'Solicitudes de transacciones POST',
                  path: "technical/transaction-requests-service/transaction-requests-post"
                },
                {
                  title: 'Autorizaciones',
                  path: "technical/transaction-requests-service/authorizations"
                }
              ]
            },
            {
              title: 'Servicio del procesador central de eventos',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: 'Descripción general',
                  path: "technical/central-event-processor/"
                },
                {
                  title: 'Manejador de eventos (marcador de posición)',
                  path: "technical/central-event-processor/event-handler-placeholder"
                },
                {
                  title: 'Gestor de notificaciones para los rechazos',
                  path: "technical/central-event-processor/notification-handler-for-rejections"
                },
                {
                  title: 'Validación de la firma',
                  path: "technical/central-event-processor/signature-validation"
                }
              ]
            },
            {
              title: 'Marco de eventos',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: 'Descripción general',
                  path: "technical/event-framework/"
                },
                {
                  title: 'Procesador de flujos de eventos',
                  path: "technical/event-stream-processor/"
                }
              ]
            },
            {
              title: 'Gestión de la seguridad y las vulnerabilidades',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: 'Descripción general sobre seguridad',
                  path: "technical/security/security-overview"
                },
                {
                  title: 'Gestión de vulnerabilidades en las dependencias',
                  path: "technical/security/dependency-vulnerability-management"
                }
              ]
            },
            {
              title: 'Adaptador de esquema de pagos SDK',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: 'Descripción general',
                  path: "technical/sdk-scheme-adapter/"
                },
                {
                  title: 'Patrones de flujo de integración',
                  path: "technical/sdk-scheme-adapter/IntegrationFlowPatterns"
                },
                {
                  title: 'Solicitud de pago - asistencia técnica',
                  path: "technical/sdk-scheme-adapter/RequestToPay"
                },
                {
                  title: 'Patrones de flujo de integración masiva',
                  path: "technical/sdk-scheme-adapter/IntegrationBulkFlowPatterns"
                },
                {
                  title: 'Pruebas de uso',
                  path: "technical/sdk-scheme-adapter/usage/"
                },
                {
                  title: 'Compatibilidad con transferencias masivas',
                  collapsable: true,
                  sidebarDepth: 2,
                  children: [
                    {
                      title: 'Descripción general',
                      path: "technical/sdk-scheme-adapter/BulkEnhancements/"
                    },
                    {
                      title: 'API',
                      path: "technical/sdk-scheme-adapter/BulkEnhancements/SDKBulk-API-Design"
                    }, {
                      title: 'Diseño de DDD y Event Sourcing',
                      path: "technical/sdk-scheme-adapter/BulkEnhancements/SDKBulk-EventSourcing-Design"
                    }, {
                      title: 'Pruebas',
                      path: "technical/sdk-scheme-adapter/BulkEnhancements/SDKBulk-Tests"
                    }
                  ]
                }
              ]
            },
            {
              title: 'Kit de herramientas de pruebas de aprendizaje automático',
              collapsable: true,
              children: [
                {
                  title: 'Descripción general',
                  path: "technical/ml-testing-toolkit/"
                }
              ]
            }
          ]
        },
        {
          title: 'Arquitectura de referencia',
          // path: './HubOperations/TechOps/tech-ops-introduction',
          collapsable: true, // optional, defaults to true
          sidebarDepth: 1,    // optional, defaults to 1
          children: [
            {
              title: 'Contextos delimitados',
              // path: 'reference-architecture/boundedContexts/',      // optional, link of the title, which should be an absolute path and must exist
              //collapsable: false,
              initialOpenGroupIndex: -1,
              children: [
                {
                  title: 'Términos y convenciones habituales',
                  path: 'reference-architecture/boundedContexts/commonTermsConventions/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Búsqueda de cuenta y localización de cuentas',
                  path: 'reference-architecture/boundedContexts/accountLookupAndDiscovery/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Cuentas y saldos',
                  path: 'reference-architecture/boundedContexts/accountsAndBalances/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Cotizaciones/Acuerdos',
                  path: 'reference-architecture/boundedContexts/quotingAgreement/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Auditoría',
                  path: 'reference-architecture/boundedContexts/auditing/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'API de interoperabilidad de FSP',
                  path: 'reference-architecture/boundedContexts/fspInteropApi/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Tala de árboles',
                  path: 'reference-architecture/boundedContexts/logging/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Notificaciones y alertas',
                  path: 'reference-architecture/boundedContexts/notificationsAndAlerts/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Gestión del ciclo de vida de los participantes',
                  path: 'reference-architecture/boundedContexts/participantLifecycleManagement/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                //{
                //  title: 'Monitoreo de plataformas',
                //  path: '/boundedContexts/platformMonitoring/',      // optional, link of the title, which should be an absolute path and must exist
                // children: [ /* ... */ ],
                //},
                {
                  title: 'Informes',
                  path: 'reference-architecture/boundedContexts/reporting/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Planificación',
                  path: 'reference-architecture/boundedContexts/scheduling/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Seguridad',
                  path: 'reference-architecture/boundedContexts/security/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Asentamientos',
                  path: 'reference-architecture/boundedContexts/settlements/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'API de terceros',
                  path: 'reference-architecture/boundedContexts/thirdPartyApi/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
                {
                  title: 'Transferencias',
                  path: 'reference-architecture/boundedContexts/transfers/',      // optional, link of the title, which should be an absolute path and must exist
                  // children: [ /* ... */ ],
                },
              ],
            },
            {
              title: 'Lista de interfaces comunes',
              path: 'reference-architecture/boundedContexts/commonInterfaces/',      // optional, link of the title, which should be an absolute path and must exist
              // children: [ /* ... */ ],
            },


            {
              title: 'Cómo llevarlo a cabo',
              path: 'reference-architecture/howToImplement/',      // optional, link of the title, which should be an absolute path and must exist
              // children: [ /* ... */ ],
            },
            {
              title: 'Glosario',
              path: 'reference-architecture/glossary/',      // optional, link of the title, which should be an absolute path and must exist
              // children: [ /* ... */ ],
            },
            {
              title: 'Lecturas recomendadas',
              path: 'reference-architecture/furtherReading/',      // optional, link of the title, which should be an absolute path and must exist
              // children: [ /* ... */ ],
            }
          ]
        },
        {
          title: 'API de Mojaloop',
          collapsable: false, // optional, defaults to true
          sidebarDepth: 1,    // optional, defaults to 1
          children: [
            {
              title: 'API de FSPIOP',
              collapsable: true,
              sidebarDepth: 4,
              children: [
                {
                  title: 'Descripción general (en inglés)',
                  path: '/technical/api/fspiop/',
                },
                {
                  title: 'Definiciones de la API',
                  collapsable: false,
                  children: [
                    {
                      title: 'v1.1 (actual) (en inglés)',
                      path: '/technical/api/fspiop/v1.1/api-definition'
                    },
                    {
                      title: 'Versiones anteriores',
                      children: [
                        ['/technical/api/fspiop/v1.0/api-definition', 'v1.0 (en inglés)'],
                      ]
                    }
                  ]
                },
                {
                  title: 'Modelo lógico de datos (en inglés)',
                  path: '/technical/api/fspiop/logical-data-model',
                  collapsable: true
                },
                {
                  title: 'Patrones de transacción genéricos (en inglés)',
                  path: '/technical/api/fspiop/generic-transaction-patterns',
                  collapsable: true
                },
                {
                  title: 'Caso de uso (en inglés)',
                  path: '/technical/api/fspiop/use-cases'
                },
                {
                  title: 'Reglas de enlace JSON (en inglés)',
                  path: '/technical/api/fspiop/json-binding-rules'
                },
                {
                  title: 'Reglas del programa (en inglés)',
                  path: '/technical/api/fspiop/scheme-rules',
                },
                {
                  title: 'Prácticas recomendadas en materia de PKI (en inglés)',
                  path: '/technical/api/fspiop/pki-best-practices',
                },
                {
                  title: 'Firma (v1.1) (en inglés)',
                  path: '/technical/api/fspiop/v1.1/signature',
                },
                {
                  title: 'Cifrado (v1.1) (en inglés)',
                  path: '/technical/api/fspiop/v1.1/encryption',
                },
                {
                  title: 'Glosario (en inglés)',
                  path: '/technical/api/fspiop/glossary',
                },
              ]
            },
            {
              title: 'API ISO-20022',
              collapsable: true,
              sidebarDepth: 4,
              children: [
                {
                  title: 'Descripción general (en inglés)',
                  path: '/technical/api/iso20022/',
                },]
            },
            {
              title: 'API de administración',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: 'Descripción general (en inglés)',
                  path: '/technical/api/administration/'
                },
                {
                  title: 'API del libro mayor central (en inglés)',
                  path: '/technical/api/administration/central-ledger-api',
                },
              ]
            },
            {
              title: 'API de liquidación',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                ['/technical/api/settlement/', 'Descripción general (en inglés)'],
              ]
            },
            {
              title: 'API de terceros',
              collapsable: true,
              sidebarDepth: 2,
              children: [
                {
                  title: 'Descripción general (en inglés)',
                  path: '/technical/api/thirdparty/',
                },
                {
                  title: 'Patrones de transacción',
                  collapsable: true,
                  children: [
                    {
                      title: 'Vínculos entre patrones de transacción (en inglés)',
                      path: '/technical/api/thirdparty/transaction-patterns-linking'
                    },
                    {
                      title: 'Transferencia de patrones de transacción (en inglés)',
                      path: '/technical/api/thirdparty/transaction-patterns-transfer'
                    }
                  ]
                },
                {
                  title: 'Modelos de datos (en inglés)',
                  path: '/technical/api/thirdparty/data-models',
                  collapsable: true
                },
              ]
            },
            {
              title: 'Varios',
              collapsable: true,
              children: [
                ['/technical/api/fspiop/glossary', 'Glosario (en inglés)'],
                ['/technical/api/license', 'Licencia (en inglés)'],
              ],
            }
          ]
        },
        {
          title: 'Operaciones del Hub de Mojaloop',
          collapsable: true, // optional, defaults to true
          sidebarDepth: 1,    // optional, defaults to 1
          children: [
            {
              title: 'Contextos delimitados',
              // path: 'reference-architecture/boundedContexts/',      // optional, link of the title, which should be an absolute path and must exist
              //collapsable: false,
              initialOpenGroupIndex: -1,
              children: [
                '',
                'business-operations-framework/SecurityBC',
                'business-operations-framework/Microfrontend-JAMStack',
                'business-operations-framework/ReportingBC',
                'business-operations-framework/ReportDeveloperGuide',
                {
                  title: 'Implementación de operaciones de liquidación',
                  path: 'business-operations-framework/SettlementBC'
                }
              ]
            }
          ]
        }
      ],
    }
  },

  /**
   * Apply plugins，ref：https://v1.vuepress.vuejs.org/zh/plugin/
   */
  plugins: [
    '@vuepress/plugin-back-to-top',
    '@vuepress/plugin-medium-zoom',
    'versioning'
  ],

  locales: {
    '/': {
      lang: 'en-US',
      title: 'Mojaloop Documentation',
      description: '',
    },
    '/fr/': {
      lang: 'fr-FR',
      title: 'Documentation Mojaloop',
      description: 'Documentation officielle du projet Mojaloop',
    },
    '/es/': {
      lang: 'es-419',
      title: 'Documentación de Mojaloop',
      description: 'Documentación oficial del proyecto Mojaloop',
    },
  },
};
