import Link from 'next/link';
import { getAllArticles } from '../../lib/mdx';

export default function Home() {
  const articles = getAllArticles();

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-12">
      <section className="text-center py-20 bg-blue-600 text-white rounded-2xl mb-16 shadow-lg">
        <h1 className="text-4xl sm:text-5xl font-extrabold tracking-tight mb-4">
          Master Tech & Programming
        </h1>
        <p className="text-lg sm:text-xl max-w-2xl mx-auto text-blue-100">
          A dedicated resource hub for computer science students. Explore in-depth tutorials on Python, Java, JavaScript, and modern AI Tools.
        </p>
      </section>

      <section>
        <h2 className="text-3xl font-bold tracking-tight text-gray-900 mb-8">Latest Tutorials</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {articles.map((article) => (
            <article key={article.slug} className="bg-white rounded-xl shadow-sm border border-gray-100 overflow-hidden hover:shadow-md transition-shadow duration-200">
              <div className="p-6">
                <div className="flex items-center mb-3">
                  <span className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-blue-100 text-blue-800">
                    {article.frontmatter.category}
                  </span>
                  <time className="ml-3 text-xs text-gray-500">
                    {article.frontmatter.date}
                  </time>
                </div>
                <h3 className="text-xl font-semibold text-gray-900 mb-2 line-clamp-2">
                  <Link href={`/blog/${article.slug}`} className="hover:text-blue-600 transition-colors">
                    {article.frontmatter.title}
                  </Link>
                </h3>
                <p className="text-gray-600 mb-4 line-clamp-3 text-sm">
                  {article.frontmatter.description}
                </p>
                <div className="mt-4">
                  <Link href={`/blog/${article.slug}`} className="text-sm font-medium text-blue-600 hover:text-blue-500 inline-flex items-center">
                    Read more
                    <svg className="ml-1 w-4 h-4" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                    </svg>
                  </Link>
                </div>
              </div>
            </article>
          ))}
        </div>
      </section>
    </div>
  );
}
