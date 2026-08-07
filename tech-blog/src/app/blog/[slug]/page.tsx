import { MDXRemote } from 'next-mdx-remote/rsc';
import rehypePrettyCode from 'rehype-pretty-code';
import { getArticleBySlug, getArticleSlugs } from '../../../../lib/mdx';
import ArticleLayout from '../../../../components/ArticleLayout';

export async function generateStaticParams() {
  const slugs = getArticleSlugs();
  return slugs.map((slug) => ({
    slug: slug.replace(/\.mdx$/, ''),
  }));
}

export async function generateMetadata(
  props: {
    params: Promise<{ slug: string }>
  }
) {
  const params = await props.params;
  const article = getArticleBySlug(params.slug);
  return {
    title: `${article.frontmatter.title} | TechBlog`,
    description: article.frontmatter.description,
  };
}

export default async function BlogPost(
  props: {
    params: Promise<{ slug: string }>
  }
) {
  const params = await props.params;
  const article = getArticleBySlug(params.slug);

  const options: any = {
    mdxOptions: {
      rehypePlugins: [
        [rehypePrettyCode, { theme: 'github-dark' }],
      ],
    },
  };

  return (
    <ArticleLayout>
      <header className="mb-8">
        <h1 className="text-4xl font-extrabold tracking-tight text-gray-900 sm:text-5xl mb-4">
          {article.frontmatter.title}
        </h1>
        <div className="flex items-center text-gray-500 text-sm">
          <span className="inline-flex items-center px-2.5 py-0.5 rounded-full font-medium bg-blue-100 text-blue-800 mr-3">
            {article.frontmatter.category}
          </span>
          <time dateTime={article.frontmatter.date}>
            {article.frontmatter.date}
          </time>
        </div>
      </header>

      <div className="prose prose-lg prose-blue max-w-none">
        <MDXRemote source={article.content} options={options} />
      </div>
    </ArticleLayout>
  );
}
