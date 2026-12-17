import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import starlightLlmsTxt from 'starlight-llms-txt';
import markdownMirrors from './src/integrations/markdown-mirrors.mjs';

export default defineConfig({
  site: 'https://obenno.github.io',
  base: '/doc-skills',
  integrations: [
    starlight({
      title: 'doc-skills',
      description:
        'Framework-agnostic, portable Agent Skills for full-lifecycle technical documentation, multi-lens auditing, and release notes.',
      social: [
        {
          icon: 'github',
          label: 'GitHub',
          href: 'https://github.com/obenno/doc-skills',
        },
      ],
      editLink: {
        baseUrl: 'https://github.com/obenno/doc-skills/edit/main/website/',
      },
      customCss: ['./src/styles/custom.css'],
      components: {
        Head: './src/components/Head.astro',
        PageTitle: './src/components/PageTitle.astro',
      },
      plugins: [
        starlightLlmsTxt({
          projectName: 'doc-skills',
          description:
            'Portable pure-Markdown Agent Skills (doc-writing, doc-audit, release-notes) covering 4-facet software profiling, information architecture, reality verification, multi-lens auditing, and changelog compilation.',
          customSelectors: {
            all: ['.sl-anchor-link', '.doc-skills-md-bar'],
          },
          promote: ['index*', 'getting-started*', 'skills/**'],
        }),
      ],
      sidebar: [
        {
          label: 'Getting Started',
          items: [
            { label: 'Introduction & Install', slug: 'getting-started' },
            { label: '4-Facet Profiling Model', slug: 'concepts/facet-profiles' },
          ],
        },
        {
          label: 'Skills',
          items: [
            { label: 'doc-writing (Lifecycle)', slug: 'skills/doc-writing' },
            { label: 'doc-audit (Multi-Lens)', slug: 'skills/doc-audit' },
            { label: 'release-notes (Changelogs)', slug: 'skills/release-notes' },
          ],
        },
        {
          label: 'AI Agents & Research',
          items: [
            { label: 'Using with AI Agents', slug: 'agents' },
            { label: 'Research & Design Notes', slug: 'research' },
          ],
        },
      ],
    }),
    markdownMirrors(),
  ],
});
